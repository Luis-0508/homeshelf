"""Builds the shipping wallpaper set for HomeShelf from the generator masters.

  design-src/wallpapers/wp-<id>-master.png  (1536x1024)  ->
  app/assets/wallpapers/wp-<id>.jpg, wp-<id>-blur.jpg, wp-<id>-thumb.jpg,
  wp-auto-thumb.jpg, plus app/icon.png from design-src/icon/icon-master.png
  and app/assets/brand/openluis-mark-80.png.

Usage: .venv/Scripts/python -I tools/make_wallpapers.py
Needs Pillow and numpy (only in the repo .venv). See ASSETS.md section 4.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "design-src", "wallpapers")
OUT = os.path.join(ROOT, "app", "assets", "wallpapers")
IDS = ["dusk", "dawn", "day", "golden", "night"]
AUTO_ORDER = ["dawn", "day", "golden", "dusk", "night"]

# The generator puts the horizon at ~63 % of the frame; the design wants it at
# ~57 % of the 1080 px wallpaper. Crop 864 of the 1024 rows starting here
# (instead of centred at 80) to move it up.
CROP_TOP = 150
BUDGET_WALL = 300 * 1024
BUDGET_BLUR = 60 * 1024
BUDGET_THUMB = 25 * 1024
rng = np.random.default_rng(18845)


def noise(img, sigma):
    a = np.asarray(img.convert("RGB"), dtype=np.float32)
    n = rng.normal(0.0, sigma, a.shape[:2]).astype(np.float32)[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8), "RGB")


def save_jpeg(img, path, q, floor, budget):
    while True:
        img.save(path, "JPEG", quality=q, subsampling=2, optimize=False, progressive=False)
        size = os.path.getsize(path)
        if size <= budget or q <= floor:
            return q, size
        q -= 2


def rel_lum(a):
    c = a.astype(np.float32) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.0722 * lin[..., 2]


def build_wallpaper(wid):
    master = Image.open(os.path.join(SRC, "wp-%s-master.png" % wid)).convert("RGB")
    if master.size != (1536, 1024):
        sys.exit("master %s has size %s, expected 1536x1024" % (wid, master.size))
    full = master.crop((0, CROP_TOP, 1536, CROP_TOP + 864)).resize((1920, 1080), Image.LANCZOS)
    full = noise(full, 1.2)
    wall = os.path.join(OUT, "wp-%s.jpg" % wid)
    q, size = save_jpeg(full, wall, 84, 78, BUDGET_WALL)
    saved = Image.open(wall).convert("RGB")

    blur = saved.resize((960, 540), Image.LANCZOS).filter(ImageFilter.GaussianBlur(22))
    blur = ImageEnhance.Brightness(ImageEnhance.Color(blur).enhance(1.12)).enhance(1.04)
    blur = noise(blur, 2.0)
    bq, bsize = save_jpeg(blur, os.path.join(OUT, "wp-%s-blur.jpg" % wid), 80, 70, BUDGET_BLUR)

    thumb = saved.resize((352, 198), Image.LANCZOS)
    tq, tsize = save_jpeg(thumb, os.path.join(OUT, "wp-%s-thumb.jpg" % wid), 78, 70, BUDGET_THUMB)

    a = np.asarray(saved)
    mean = tuple(int(round(v)) for v in a.reshape(-1, 3).mean(axis=0))
    clock = rel_lum(a[0:420, 0:900])
    dock = rel_lum(np.asarray(blur)[334:492, 129:831])  # x258-1662, y668-984 at half scale
    clock_max = 0.40 if wid == "day" else 0.30
    ok = clock.mean() <= clock_max and clock.max() <= 0.85 and dock.mean() <= 0.35
    print("%-7s wall %3d KB q%d | blur %2d KB | thumb %2d KB | mean #%02x%02x%02x | clock %.3f (max %.2f) | dock %.3f | %s" % (
        wid, size // 1024, q, bsize // 1024, tsize // 1024, mean[0], mean[1], mean[2],
        clock.mean(), clock.max(), dock.mean(), "OK" if ok else "CHECK"))
    return ok


def build_auto_thumb():
    widths = [70, 70, 70, 71, 71]
    sheet = Image.new("RGB", (352, 198))
    x = 0
    for wid, w in zip(AUTO_ORDER, widths):
        t = Image.open(os.path.join(OUT, "wp-%s-thumb.jpg" % wid))
        sheet.paste(t.crop((x, 0, x + w, 198)), (x, 0))
        x += w
    q, size = save_jpeg(sheet, os.path.join(OUT, "wp-auto-thumb.jpg"), 78, 70, BUDGET_THUMB)
    print("auto    thumb %d KB" % (size // 1024))


def build_icon():
    src = os.path.join(ROOT, "design-src", "icon", "icon-master.png")
    if not os.path.exists(src):
        print("icon master missing, skipped")
        return
    im = Image.open(src).convert("RGB")
    w, h = im.size
    ch = round(w * 846 / 1024)
    top = (h - ch) // 2
    im = im.crop((0, top, w, top + ch)).resize((512, 423), Image.LANCZOS)
    path = os.path.join(ROOT, "app", "icon.png")
    im.quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)
    print("icon.png %d KB" % (os.path.getsize(path) // 1024))


def build_brand():
    src = os.path.join(os.path.expanduser("~"), ".claude", "assets", "openluis", "openluis-mark-256.png")
    dst_dir = os.path.join(ROOT, "app", "assets", "brand")
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "openluis-mark-80.png")
    Image.open(src).convert("RGBA").resize((80, 80), Image.LANCZOS).save(dst, optimize=True)
    print("openluis-mark-80.png %d KB" % (os.path.getsize(dst) // 1024))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    results = [build_wallpaper(w) for w in IDS]
    build_auto_thumb()
    build_icon()
    build_brand()
    sys.exit(0 if all(results) else 2)
