"""Offline Edge/CDP regression suite. No TV access or app dependencies.

Setup: pip install -r tools/requirements-dev.txt
Run:   python -I tools/test_homeshelf.py   (set HOMESHELF_BROWSER for another Chromium)
The parts --contrast-only and --skip-contrast can run side by side; together
they equal the full run.
The harness is injected before page scripts, never shipped in app/.
"""
import base64
import io
import json
import os
import re
import socket
import sys
import subprocess
import tempfile
import threading
import time
import urllib.request
import zipfile
from functools import lru_cache
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import websocket
from PIL import Image, ImageChops, ImageDraw, ImageStat

ROOT = Path(__file__).resolve().parents[1]
EDGE = os.environ.get('HOMESHELF_BROWSER', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
REVIEW = ROOT / 'dist/review'
IDS = ['9Ur5IzDKqV.TizenYouTube', 'cg2m3QSB89.7tv', 'RN1MCdNq8t.Netflix', 'MCmYXNxgcu.DisneyPlus']
# Baseline for the legacy theme: the last version before the glass theme (0.2.4).
OLD = subprocess.check_output(['git', 'show', '37a0b4a:app/index.html'], cwd=ROOT).replace(b'\r\n', b'\n')
CURRENT = (ROOT / 'app/index.html').read_bytes().replace(b'\r\n', b'\n')
RESULTS = []


def check(name, condition, detail=''):
    RESULTS.append({'name': name, 'pass': bool(condition), 'detail': detail})
    print(('PASS ' if condition else 'FAIL ') + name + (': ' + str(detail) if detail else ''), flush=True)


def icon(index):
    """Neutral stand-in for an app icon, which only exists on the TV (512x423)."""
    image = Image.new('RGB', (512, 423), ['#8c3b3b', '#3b6b4a', '#7a6a2f', '#34508c'][index])
    ImageDraw.Draw(image).ellipse((156, 111, 356, 311), fill='#f2f2f2')
    data = io.BytesIO()
    image.save(data, 'PNG')
    return data.getvalue()


ICONS = [icon(i) for i in range(4)]


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path.split('?')[0] == '/__old.html':
            data = OLD.replace(b'<head>', b'<head><base href="/app/">')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(data)
        elif re.match(r'/__icon/[0-3]\.png$', self.path):
            data = ICONS[int(self.path[8])]
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.end_headers()
            self.wfile.write(data)
        else:
            super().do_GET()


HARNESS = r"""+(function () {
  var NativeDate = Date, frozen = new NativeDate(2026, 11, 10, 18, 42, 0).getTime();
  function FrozenDate(a,b,c,d,e,f,g) {
    if (!arguments.length) return new NativeDate(frozen);
    if (arguments.length === 1) return new NativeDate(a);
    return new NativeDate(a,b,c === undefined ? 1 : c,d || 0,e || 0,f || 0,g || 0);
  }
  FrozenDate.now = function () { return frozen; };
  FrozenDate.UTC = NativeDate.UTC; FrozenDate.parse = NativeDate.parse;
  FrozenDate.prototype = NativeDate.prototype; window.Date = FrozenDate;
  var ids = ['9Ur5IzDKqV.TizenYouTube','cg2m3QSB89.7tv','RN1MCdNq8t.Netflix','MCmYXNxgcu.DisneyPlus'];
  var names = ['YouTube','Joyn','Netflix','Disney+'];
  var query = new URLSearchParams(location.search);
  if (query.has('seed')) {
    localStorage.clear();
    var seed = JSON.parse(query.get('seed'));
    Object.keys(seed).forEach(function (key) { localStorage.setItem('homeshelf.' + key, seed[key]); });
    history.replaceState(null, '', location.pathname);
  }
  window.launches = []; window.exits = 0; window.registered = []; window.liveCalls = 0;
  window.tizen = {
    application: {
      getAppInfo: function (id) {
        var i = ids.indexOf(id);
        if (window.noApps) throw new Error('not installed');
        return {id: id, name: names[i], show: true, iconPath: '/__icon/' + i + '.png'};
      },
      getAppsInfo: function (ok) { ok(ids.map(this.getAppInfo)); },
      getCurrentApplication: function () { return {appInfo: {id: 'HomeShelf'}, exit: function () { window.exits++; }, getRequestedAppControl: function () { return null; }}; },
      launch: function (id, ok, fail) { window.launches.push(id); if (window.failLaunch) fail({message: 'Synthetic failure'}); }
    },
    tvinputdevice: {registerKeyBatch: function (keys) { window.registered = keys; }},
    tvwindow: {getSource: function () { return null; }, show: function () { window.liveCalls++; }, hide: function () {} }
  };
  if (query.has('blocked')) Object.defineProperty(window, 'localStorage', {get: function () { throw new Error('storage blocked'); }});
})();
"""


class Browser:
    def __init__(self, port):
        self.profile = tempfile.TemporaryDirectory(prefix='homeshelf-edge-')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            self.debug_port = sock.getsockname()[1]
        self.process = subprocess.Popen([EDGE, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-gpu-sandbox', '--no-first-run',
            '--no-default-browser-check', '--hide-scrollbars', '--force-device-scale-factor=1',
            '--window-size=1920,1080', '--remote-allow-origins=*',
            '--remote-debugging-port=' + str(self.debug_port), '--user-data-dir=' + self.profile.name,
            'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                targets = json.load(urllib.request.urlopen('http://127.0.0.1:%s/json' % self.debug_port, timeout=1))
                target = next(t for t in targets if t['type'] == 'page')
                break
            except Exception:
                time.sleep(.1)
        else:
            raise RuntimeError('Edge did not expose CDP')
        self.ws = websocket.create_connection(target['webSocketDebuggerUrl'], timeout=20)
        self.serial = 0
        self.base = 'http://127.0.0.1:%s' % port
        self.call('Page.enable')
        self.call('Runtime.enable')
        self.call('Emulation.setDeviceMetricsOverride', {'width': 1920, 'height': 1080, 'deviceScaleFactor': 1, 'mobile': False})
        self.call('Page.addScriptToEvaluateOnNewDocument', {'source': HARNESS})

    def call(self, method, params=None):
        self.serial += 1
        self.ws.send(json.dumps({'id': self.serial, 'method': method, 'params': params or {}}))
        while True:
            message = json.loads(self.ws.recv())
            if message.get('id') == self.serial:
                if 'error' in message:
                    raise RuntimeError(message['error'])
                return message.get('result', {})

    def js(self, expression):
        result = self.call('Runtime.evaluate', {'expression': expression, 'returnByValue': True, 'awaitPromise': True})
        if 'exceptionDetails' in result:
            raise RuntimeError(result['exceptionDetails'])
        return result.get('result', {}).get('value')

    def page(self, seed=None, old=False, blocked=False):
        from urllib.parse import quote
        path = '/__old.html' if old else '/app/index.html'
        if seed is not None:
            path += '?seed=' + quote(json.dumps(seed))
        if blocked:
            path += ('&' if '?' in path else '?') + 'blocked=1'
        self.call('Page.navigate', {'url': self.base + path})
        for _ in range(100):
            try:
                if self.js('document.readyState === "complete" && !!document.getElementById("clock").textContent'):
                    break
            except RuntimeError:
                pass
            time.sleep(.05)
        self.js('document.fonts.ready.then(function(){return true;})')
        time.sleep(1.05)

    def key(self, code, kind='both', repeat=False):
        for event in (['keydown', 'keyup'] if kind == 'both' else [kind]):
            self.js('document.dispatchEvent(new KeyboardEvent(%s,{keyCode:%s,which:%s,bubbles:true,cancelable:true,repeat:%s}))' % (json.dumps(event), code, code, json.dumps(repeat)))

    def screenshot(self, name):
        time.sleep(1.05)
        png = base64.b64decode(self.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': False})['data'])
        image = Image.open(io.BytesIO(png)).convert('RGB')
        image.save(REVIEW / name)
        check('screenshot ' + name, image.size == (1920,1080) and sum(ImageStat.Stat(image).stddev) > 10)
        return image

    def close(self):
        try:
            self.call('Browser.close')
        except Exception:
            pass
        self.ws.close()
        self.process.wait(timeout=15)
        try:
            self.profile.cleanup()
        except PermissionError:
            pass


def focused(b):
    return b.js('(document.querySelector("#sheet .focus") || {}).getAttribute("data-value")')


def contrast(b):
    """Worst sampled pixel under each text box, including actual scrim/glass layers.

    Transparent text keeps layout and backgrounds intact. Sample every pixel
    under the text ranges, excluding text shadows.
    """
    selector = '#clock,#date,#msg,#dock .name,#sheet h1,#sheet .close-hint,#sheet .row-title,#sheet .helper,#sheet .thumb-name,#sheet .segment,#sheet footer'
    boxes = b.js('''(function(){return Array.prototype.map.call(document.querySelectorAll(%s),function(el){
      if(document.body.className === 'settings' && !document.getElementById('sheet').contains(el)) return {w:0,h:0};
      var range=document.createRange();range.selectNodeContents(el);
      if(el.tagName === 'FOOTER') range.selectNode(el.lastChild);
      var r=range.getBoundingClientRect(),s=getComputedStyle(el);
      return {name:el.className || el.id || el.tagName,x:r.left,y:r.top,w:r.width,h:r.height,color:s.color,size:parseFloat(s.fontSize)};
    }).filter(function(r){return r.w>0 && r.h>0;});})()''' % json.dumps(selector))
    b.js('''(function(){var style=document.createElement('style');style.id='contrast-probe';style.textContent=%s;document.head.appendChild(style);})()''' % json.dumps(selector + '{color:transparent!important;text-shadow:none!important;} #sheet footer img,#dock .pip{visibility:hidden!important;}'))
    png = base64.b64decode(b.call('Page.captureScreenshot', {'format':'png'})['data'])
    image = Image.open(io.BytesIO(png)).convert('RGB')
    b.js('document.getElementById("contrast-probe").remove()')
    @lru_cache(maxsize=131072)
    def lum(rgb):
        values = [v / 255 for v in rgb]
        values = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in values]
        return .2126 * values[0] + .7152 * values[1] + .0722 * values[2]
    results = []
    for box in boxes:
        components = [float(v) for v in re.findall(r'[\d.]+',box['color'])]
        fg, alpha = components[:3], components[3] if len(components) > 3 else 1
        worst = 100
        for y in range(max(0,round(box['y'])), min(1080,round(box['y']+box['h']))):
            for x in range(max(0,round(box['x'])),min(1920,round(box['x']+box['w']))):
                bg = image.getpixel((x,y))
                rendered = [alpha*f+(1-alpha)*v for f,v in zip(fg,bg)]
                a,c = lum(tuple(rendered)),lum(bg)
                ratio = (max(a,c)+.05)/(min(a,c)+.05)
                worst = min(worst,ratio)
        results.append((box['name'],round(worst,3),3 if box['size']>=28 else 4.5))
    return results


def main():
    REVIEW.mkdir(parents=True, exist_ok=True)
    old_css = re.search(rb'<style>(.*?)</style>', OLD, re.S).group(1)
    new_css = re.search(rb'<style id="legacy-css">(.*?)</style>', CURRENT, re.S).group(1)
    check('legacy stylesheet byte comparison', old_css == new_css, '%s bytes' % len(old_css))
    scripts = '\n'.join(re.findall(r'<script[^>]*>(.*?)</script>', CURRENT.decode(), re.S))
    # Strip comments and strings before scanning ES2015 syntax (old comments contain backticks).
    stripped = re.sub(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', ' ', scripts, flags=re.S)
    forbidden = re.findall(r'=>|\blet\s|\bconst\s|`|\bclass\s|\basync\b', stripped)
    check('ES5 shipped JavaScript', not forbidden, '0 forbidden syntax tokens' if not forbidden else forbidden)
    package = io.BytesIO()
    with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as archive:
        for file in sorted((ROOT / 'app').rglob('*')):
            if file.is_file():
                archive.write(file, file.relative_to(ROOT / 'app'))
    check('unsigned WGT zip size < 2.6 MB', len(package.getvalue()) < 2_600_000, '%s bytes' % len(package.getvalue()))
    server = ThreadingHTTPServer(('127.0.0.1',0), partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    b = Browser(server.server_port)
    try:
        contrast_results = {}
        for effects in ([] if '--skip-contrast' in sys.argv else ['full','reduced']):
            for wall in ['dusk','dawn','day','golden','night']:
                b.page({'wallpaper':wall,'effects':effects})
                b.js('document.getElementById("msg").textContent="Start fehlgeschlagen: Synthetic failure";')
                b.js('document.dispatchEvent(new Event("visibilitychange"));')
                # The real launch-error path also recomputes glass offsets.
                b.js('window.failLaunch=true;'); b.key(13)
                home = contrast(b)
                b.key(40); time.sleep(.4)
                settings = contrast(b)
                contrast_results[wall+'-'+effects] = {'home':home,'settings':settings}
                failures = [r for r in home+settings if r[1] < r[2]]
                check('contrast '+wall+' '+effects, not failures, failures or 'all text boxes meet 3:1 / 4.5:1')
        if contrast_results:
            (REVIEW / 'contrast-results.json').write_text(json.dumps(contrast_results,indent=2),encoding='utf-8')
        if '--contrast-only' in sys.argv:
            return 0 if all(r['pass'] for r in RESULTS) else 1
        # Warm image decode/cache before the paired raster comparisons.
        b.page({'theme':'legacy'}, old=True)
        pixel_diffs = []
        for i in range(4):
            seed = {'theme':'legacy', 'focusAppId': IDS[i]}
            b.page(seed, old=True)
            old_image = b.screenshot('legacy-head-focus-%s.png' % i)
            b.page(seed)
            new_image = b.screenshot('legacy-focus-%s.png' % i)
            diff = ImageChops.difference(old_image, new_image)
            pixels = sum(1 for pixel in diff.convert('RGB').get_flattened_data() if pixel != (0,0,0))
            pixel_diffs.append(pixels)
            check('legacy pixel diff focus %s' % i, pixels == 0, '%s differing pixels' % pixels)
        b.page({})
        check('default glass/dusk/full before paint', b.js('[document.documentElement.dataset.theme,document.documentElement.dataset.wall,document.documentElement.dataset.fx,document.getElementById("legacy-css").sheet.disabled]') == ['glass','dusk','full',True])
        check('automatic seasonal time bands', b.js('[0,8,12,15,17,19].map(function(h){return homeshelfPreferences.automatic(new Date(2026,11,10,h,0,0));})') == ['night','dawn','day','golden','dusk','night'])
        check('glass backgrounds follow page offsets', b.js('Math.abs(parseFloat(document.getElementById("dock").style.getPropertyValue("--gx")) + 282) < .001 && Math.abs(parseFloat(document.getElementById("dock").style.getPropertyValue("--gy")) + 681.5) < .001'))
        check('four apps and colour registration', b.js('document.querySelectorAll("#dock .tile").length === 4 && registered.length === 4'))
        if not (ROOT / 'app/assets/apps/youtube.svg').exists():
            check('missing icon override falls back to the TV icon', b.js('document.querySelector("#dock .tile img").getAttribute("src")') == '/__icon/0.png')
        b.key(13, 'keyup')
        b.key(13, 'keydown', True); b.key(13, 'keyup')
        check('orphan and repeat OK ignored', b.js('launches.length') == 0)
        b.key(39)
        check('right moves focus', b.js('document.querySelector("#dock .focus").appId') == IDS[1])
        b.key(13)
        check('matching OK launches focused app', b.js('launches') == [IDS[1]])
        b.key(37); b.key(38)
        check('left moves, up stays on dock', b.js('document.querySelector("#dock .focus").appId') == IDS[0])
        b.key(40)
        check('Down on dock opens sheet', b.js('document.getElementById("sheet").className') == 'glass open')
        check('settings opens on selected theme', focused(b) == 'glass')
        b.key(13, 'keyup')
        check('opening resets OK guard', b.js('localStorage.getItem("homeshelf.theme")') is None)
        reached = {focused(b)}
        b.key(39); reached.add(focused(b))
        b.key(13)
        check('theme switches immediately to legacy', b.js('document.documentElement.dataset.theme === "legacy" && !document.getElementById("legacy-css").sheet.disabled'))
        b.key(40)
        check('legacy skips disabled rows', focused(b) == 'legacy' and b.js('document.querySelectorAll("#sheet button:disabled").length') == 8)
        b.key(10009)
        check('Back closes settings without exit', b.js('document.body.className === "" && exits === 0'))
        b.page()
        check('theme persists after reload', b.js('document.documentElement.dataset.theme') == 'legacy')
        for code in range(403,407):
            b.key(code)
        check('legacy colour keys launch PINNED', b.js('launches') == IDS)
        b.key(40)
        check('legacy Down moves to last tile first', b.js('document.querySelector("#grid .focus").appId') == IDS[3] and b.js('document.body.className') == '')
        b.key(40)
        check('legacy Down at edge opens settings', b.js('document.body.className') == 'settings')
        b.key(37); b.key(13)
        check('switch back to glass', b.js('document.documentElement.dataset.theme') == 'glass')
        b.key(40)
        # Visit all six wallpaper controls, OK applies every one.
        for _ in range(6):
            b.key(37)
        for i, value in enumerate(['dawn','day','golden','dusk','night','auto']):
            reached.add(focused(b)); b.key(13)
            check('wallpaper applies ' + value, b.js('localStorage.getItem("homeshelf.wallpaper")') == value)
            if i < 5:
                b.key(39)
        b.key(40); reached.add(focused(b)); b.key(13)
        b.key(39); reached.add(focused(b)); b.key(13)
        check('all ten settings controls reached by arrows and OK', reached == {'glass','legacy','dawn','day','golden','dusk','night','auto','full','reduced'}, sorted(reached))
        time.sleep(.2)
        check('reduced effects removes wall transform and sheen', b.js('getComputedStyle(document.getElementById("wall")).transform === "none" && getComputedStyle(document.querySelector(".sheen")).display === "none"'))
        for code in range(403,407):
            b.key(code)
        check('colour keys launch PINNED while sheet open', b.js('launches.slice(-4)') == IDS)
        b.key(10009)
        for code in range(403,407):
            b.key(code)
        check('colour keys launch PINNED on home', b.js('launches.slice(-4)') == IDS)
        b.page()
        check('wallpaper and effects persist', b.js('[homeshelfPreferences.wallpaper,document.documentElement.dataset.fx]') == ['auto','reduced'])
        b.key(10009)
        check('Back on home exits', b.js('exits') == 1)
        b.page({'theme':'garbage','wallpaper':'<bad>','effects':'null'})
        check('corrupt storage defaults', b.js('[document.documentElement.dataset.theme,document.documentElement.dataset.wall,document.documentElement.dataset.fx]') == ['glass','dusk','full'])
        b.page({}, blocked=True)
        check('blocked storage defaults and remains usable', b.js('document.documentElement.dataset.theme === "glass" && document.querySelectorAll("#dock .tile").length === 4'))
        b.key(40); b.key(39); b.key(13)
        check('blocked storage allows theme change', b.js('document.documentElement.dataset.theme') == 'legacy')
        b.page({})
        for _ in range(4):
            b.key(39)
        check('orb never overwrites app focus memory', b.js('localStorage.getItem("homeshelf.focusAppId")') == IDS[3])
        b.key(13)
        check('OK on orb opens sheet, never applies', b.js('document.body.className === "settings" && localStorage.getItem("homeshelf.theme") === null'))
        b.key(10009); b.key(13,'keyup')
        check('close restores orb and disarms OK', b.js('document.getElementById("orb").className === "glass focus" && launches.length === 0 && document.body.className === ""'))
        b.page({})
        b.key(13,'keydown'); b.js('document.dispatchEvent(new Event("visibilitychange"))'); b.key(13,'keyup')
        check('visibility change resets OK guard', b.js('launches.length') == 0)
        b.js('window.failLaunch = true'); b.key(13)
        check('failed launch stays on object and in message', b.js('document.querySelector(".name.failed").textContent === "Start fehlgeschlagen" && document.getElementById("msg").textContent.indexOf("Synthetic failure") >= 0'))
        b.key(13)
        b.js('new Promise(function(resolve){setTimeout(resolve,5100);})')
        check('repeated launch failures restore original label after five seconds', b.js('!document.querySelector(".name.failed") && document.querySelector("#dock .name").textContent === "YouTube"'))
        # Fixed viewport visual fixtures; no judgment of aesthetic quality is claimed.
        for wall in ['dusk','dawn','day','golden','night']:
            b.page({'wallpaper':wall})
            b.screenshot('glass-home-' + wall + '.png')
        for i in [0,3]:
            b.page({'focusAppId':IDS[i]})
            b.screenshot('glass-focus-' + str(i) + '.png')
        b.key(40)
        b.screenshot('glass-settings.png')
        check('settings contains no overflowing text controls', b.js('Array.prototype.every.call(document.querySelectorAll("#sheet .thumb-name,#sheet .segment"),function(el){return el.scrollWidth <= el.clientWidth;})'))
        b.page({'theme':'legacy'})
        b.screenshot('legacy-home.png')
        # Empty installed-app set is still operable through the orb.
        b.js('window.noApps = true; document.dispatchEvent(new Event("visibilitychange"))')
        check('legacy empty state', b.js('document.querySelectorAll("#grid .tile").length === 0'))
        b.key(40); b.key(37); b.key(13); b.key(10009)
        check('glass empty state keeps centered orb', b.js('document.getElementById("dock").style.display === "none" && document.getElementById("orb").style.left === "896px"'))
        check('legacy pixel proof total', sum(pixel_diffs) == 0, '%s differing pixels across four focus states' % sum(pixel_diffs))
    finally:
        b.close()
        server.shutdown()
    passed = sum(item['pass'] for item in RESULTS)
    print('RESULT: %s passed, %s failed' % (passed, len(RESULTS)-passed))
    (REVIEW / 'test-results.json').write_text(json.dumps({'passed':passed, 'failed':len(RESULTS)-passed, 'checks':RESULTS}, indent=2, ensure_ascii=False), encoding='utf-8')
    return 0 if passed == len(RESULTS) else 1


if __name__ == '__main__':
    raise SystemExit(main())
