---
name: HomeShelf Glas
description: Liquid-Glass home screen for a 2018 Samsung TV. One glass shelf, one clock, one place in five lights.
colors:
  text: "#ffffff"
  text-secondary: "rgba(255,255,255,0.80)"
  text-tertiary: "rgba(255,255,255,0.70)"
  text-on-selected: "#10142a"
  selected-fill: "rgba(255,255,255,0.92)"
  glass-sheen-top: "rgba(255,255,255,0.14)"
  glass-sheen-bottom: "rgba(255,255,255,0.03)"
  rim-top: "rgba(255,255,255,0.55)"
  rim-left: "rgba(255,255,255,0.30)"
  rim-right: "rgba(255,255,255,0.10)"
  rim-bottom: "rgba(255,255,255,0.06)"
  shadow: "rgba(4,8,20,0.34)"
  error-text: "#ffb4a8"
  key-red: "#e53935"
  key-green: "#43a047"
  key-yellow: "#fdd835"
  key-blue: "#1e88e5"
  dusk-accent: "#a9b8ff"
  dusk-tint: "rgba(14,16,40,0.34)"
  dusk-base: "#525695"
  dawn-accent: "#ffc2a8"
  dawn-tint: "rgba(28,24,48,0.36)"
  dawn-base: "#464a7a"
  day-accent: "#a8e6ff"
  day-tint: "rgba(10,26,46,0.50)"
  day-base: "#266b9e"
  golden-accent: "#ffc46b"
  golden-tint: "rgba(36,20,12,0.42)"
  golden-base: "#67433e"
  night-accent: "#7cf2c8"
  night-tint: "rgba(6,10,22,0.28)"
  night-base: "#062441"
  legacy-bg: "#0b0b0f"
  legacy-tile: "#1c1d24"
  legacy-text: "#f2f2f5"
typography:
  clock:
    fontFamily: "'HS Inter Display', SamsungOne, Arial, sans-serif"
    fontSize: "160px"
    fontWeight: 300
    lineHeight: 1
    letterSpacing: "-0.02em"
  date:
    fontFamily: "'HS Inter', SamsungOne, Arial, sans-serif"
    fontSize: "36px"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "0"
  title:
    fontFamily: "'HS Inter', SamsungOne, Arial, sans-serif"
    fontSize: "44px"
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  label:
    fontFamily: "'HS Inter', SamsungOne, Arial, sans-serif"
    fontSize: "28px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0"
  body:
    fontFamily: "'HS Inter', SamsungOne, Arial, sans-serif"
    fontSize: "26px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0.005em"
rounded:
  thumb: "20px"
  icon: "34px"
  sheet: "48px"
  dock: "56px"
  pill: "999px"
spacing:
  xs: "8px"
  sm: "16px"
  md: "24px"
  lg: "40px"
  xl: "56px"
  safe-x: "120px"
  safe-top: "80px"
components:
  dock:
    backgroundColor: "{colors.dusk-tint}"
    rounded: "{rounded.dock}"
    width: "1248px"
    height: "316px"
  app-icon:
    rounded: "{rounded.icon}"
    width: "264px"
    height: "218px"
  app-label:
    textColor: "{colors.text-secondary}"
    typography: "{typography.label}"
  app-label-focused:
    textColor: "{colors.text}"
  settings-orb:
    backgroundColor: "{colors.dusk-tint}"
    rounded: "{rounded.pill}"
    size: "128px"
  segment:
    textColor: "{colors.text-secondary}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    height: "60px"
    padding: "0 40px"
  segment-selected:
    backgroundColor: "{colors.selected-fill}"
    textColor: "{colors.text-on-selected}"
  wallpaper-thumb:
    rounded: "{rounded.thumb}"
    width: "176px"
    height: "99px"
  sheet:
    backgroundColor: "{colors.dusk-tint}"
    rounded: "{rounded.sheet}"
    width: "1280px"
    height: "784px"
    padding: "56px"
---

# Design System: HomeShelf Glas

Applies to `app/index.html`. The theme id is `glass` (UI name "Glas"); the
existing look is theme `legacy` (UI name "Klassisch") and is frozen. Assets and
generation prompts: [docs/ASSETS.md](docs/ASSETS.md).

## Overview

**North star: the glass shelf.** HomeShelf becomes what its name says: one
floating shelf of Liquid Glass with four apps standing on it, set in a calm
generated place (a high alpine lake) shown in one of five lights. Apple
visionOS / iOS 26 is the reference for material and behaviour: translucent
frosted panels, luminous edges, white type, objects that lift toward you when
looked at. Nothing else from Apple is copied: no SF Pro, no Apple
environments, no Apple icons.

The scene sentence that decides the scheme: one household on a sofa, 3 m away,
evening, low room light, the TV the brightest thing in the room. So the world is
mid-to-dark, the glass is cool-tinted, text is always white, and nothing large
is ever near-white.

Signature move (the one standout): **focus lifts the app off the shelf.** The
icon rises 24 px and grows 8 %, a pool of the wallpaper's own accent light
blooms on the dock beneath it, its rim catches light, one sheen sweeps across,
and the whole place drifts a few pixels against the move. Everything else is
quiet.

Raises kept from the declined challengers of the direction roll:
- *Star atlas, one ramp:* every state is a step on one light ramp (idle, focused,
  selected, pressed). No state adds a new shape, ring or colour.
- *Airport wayfinding, reserved colour:* saturated colour appears only as the
  four colour-key pips, which mean "this key starts this app". Accent light is
  for focus only.
- *Ruled page, device-pixel discipline:* every resting edge, rim and box sits on
  integer pixels; transforms exist only during focus and settle on whole pixels
  at rest (translateY values are integers, scales only on focused items).
- *Goods roster, fixed furniture:* app order equals colour-key order and never
  reflows; each app keeps its pip.
- *Ticket wallet, state stays on the object:* a failed launch is written on the
  app's own label, not only in a status line.

## Colors

Strategy: Restrained on the chrome, Committed through the wallpaper. The
wallpaper owns 100 % of the colour; UI chrome is white light and cool tint. Each
wallpaper defines four values (CSS custom properties on `<html>` via
`data-wall`):

| Wallpaper | id | `--accent` | `--tint` | `--base` (pre-load fill) | `--scrim` |
|---|---|---|---|---|---|
| Dämmerung (default) | `dusk` | `#a9b8ff` | `rgba(14,16,40,.34)` | `#525695` | `.24` |
| Morgen | `dawn` | `#ffc2a8` | `rgba(28,24,48,.36)` | `#464a7a` | `.30` |
| Tag | `day` | `#a8e6ff` | `rgba(10,26,46,.50)` | `#266b9e` | `.42` |
| Abendgold | `golden` | `#ffc46b` | `rgba(36,20,12,.42)` | `#67433e` | `.32` |
| Nacht | `night` | `#7cf2c8` | `rgba(6,10,22,.28)` | `#062441` | `.16` |

`--base` values are the measured image mean colours (see ASSETS.md). `--scrim` is the alpha of the black
top-left radial scrim behind the clock.

Fixed UI colours: text `#fff`; secondary text 80 % white; tertiary 70 % white
(never lower, never under 26 px); selected fill 92 % white with text `#10142a`;
error text `#ffb4a8`; colour-key pips keep the legacy values `#e53935`,
`#43a047`, `#fdd835`, `#1e88e5`.

Contrast gate (build must measure, per wallpaper): composite the blur twin under
each text box with `--tint`, then white text must reach >= 4.5:1 on 26 px text
and >= 3:1 on 28 px+ labels; the clock region over the raw wallpaper plus scrim
must reach >= 3:1. If a wallpaper fails, raise its `--tint` alpha in 0.04 steps
(max .50) or its `--scrim`; never darken the whole wallpaper.

## Typography

One family: **Inter** (rsms, SIL OFL 1.1), shipped as two static subset woff2
files because M56 has no variable fonts and the TV's own faces cannot be relied
on for a 300 weight. Inter is chosen over the native SamsungOne because it is the
closest licensable face to the visionOS/SF feel; SamsungOne stays the first
fallback, then Arial.

- `HS Inter Display` = InterDisplay-Light (300), subset to digits, colon and
  space only (~4 KB). Clock only. `font-feature-settings: "tnum"` so the
  minutes never jitter.
- `HS Inter` = Inter-Medium (500), subset Latin basic + Latin-1 + dashes,
  quotes, ellipsis, middle dot (~25 KB). Everything else.

Scale (fixed px, 10-foot; the clock deliberately exceeds the usual 6rem display
cap because it is read from 3 m):

| Role | Size / line | Weight | Colour |
|---|---|---|---|
| Clock | 160 / 160, -0.02em, tnum | 300 | white, text-shadow `0 2px 16px rgba(0,0,0,.22)` |
| Date | 36 / 44 | 500 | 80 % |
| Sheet title | 44 / 52, -0.01em | 500 | white |
| Label (apps, rows, segments) | 28 / 36 | 500 | 80 %, focused 100 % |
| Body (hints, thumb names, footer, messages) | 26 / 34 | 500 | 70-80 % |

No text below 26 px. No uppercase, no tracking tricks. Text on glass carries
`text-shadow: 0 1px 2px rgba(0,0,0,.30)`.

## Layout

Fixed canvas 1920x1080, absolute positioning, integer pixels. Safe frame: 120 px
left/right, 80 px top, 96 px bottom. No CSS grid, no flex `gap` (use margins).

| Element | Box (left, top, w x h) | Notes |
|---|---|---|
| `#wall` | 0, 0, 1920x1080 | fixed, `transform: translateX(p) scale(1.025)`, see parallax |
| `#clock` | 120, 80 | 160 px Light |
| `#date` | 120, 248 | 36 px |
| `#msg` pill | right 120, top 96, h 64, max-w 880 | hidden when empty |
| `#dock` | 258, 668, 1248x316 | 4 items; centred as a group with the orb |
| app item i | left = dock + 36 + i*304; icon top 694 | icon 264x218, label top 926 |
| `#orb` | 1534, 762, 128x128 | dock + 28 px gap; vertically centred on the dock |
| `#tip` | centred over orb, bottom at orb top - 16 | glass pill "Einstellungen", only while orb focused |
| `#sheet` | 320, 148, 1280x784 | settings |

Group centring: `groupW = dockW + 28 + 128`, `dockW = 72 + n*264 + (n-1)*40`,
`left = round((1920 - groupW) / 2)`. n = 0: dock hidden, orb centred, `#msg`
shows the existing "Keine der festgelegten Apps ist installiert.". n > 4: dock
stays 1248 wide and its item strip scrolls by whole items (`translateX`, steps
of 304) to keep focus visible; the strip's clipping wrapper starts 48 px above
the icons so lifted icons are not cut. The middle band (y 300-660) stays empty: the
wallpaper's horizon and mountains live there.

## Elevation & Depth

### The glass recipe (faked Liquid Glass, M56-safe)

No `backdrop-filter`. Every glass face (`.glass`: dock, orb, tip, msg pill,
sheet) is one element with four stacked backgrounds, a rim pseudo-element and
shadows:

```css
.glass {
  position: absolute; border-radius: R; overflow: hidden;
  background-color: var(--base);
  background-image:
    linear-gradient(180deg, rgba(255,255,255,.14) 0%, rgba(255,255,255,.04) 45%, rgba(255,255,255,.03) 100%), /* sheen */
    radial-gradient(ellipse 60% 80% at 0% 0%, rgba(255,255,255,.10), rgba(255,255,255,0) 70%),               /* key light */
    linear-gradient(var(--tint), var(--tint)),                                                                /* tint */
    var(--frost);                                                                                             /* blur twin */
  background-repeat: no-repeat;
  background-size: auto, auto, auto, var(--frost-w) var(--frost-h);
  background-position: 0 0, 0 0, 0 0, var(--gx) var(--gy);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.50), 0 18px 44px rgba(4,8,20,.34), 0 2px 6px rgba(4,8,20,.20);
}
.glass:before { content: ""; position: absolute; top: 0; left: 0; right: 0; bottom: 0;
  border-radius: inherit; border: 2px solid; pointer-events: none;
  border-color: rgba(255,255,255,.55) rgba(255,255,255,.10) rgba(255,255,255,.06) rgba(255,255,255,.30); }
```

- `--frost` is `url(assets/wallpapers/wp-<id>-blur.jpg)`, declared per
  `html[data-wall=<id>]` in CSS (not set from JS).
- `--frost-w/h` = `1968px 1107px` (wallpaper size x 1.025, matching the wall's
  rest scale); `1920px 1080px` when effects are reduced (scale 1).
- `--gx/--gy` are set by JS per glass element, from its untransformed page
  position (sum of `offsetLeft/offsetTop`, never `getBoundingClientRect`, so
  focus transforms do not leak in): `gx = -(left + 960*(S-1))`,
  `gy = -(top + 540*(S-1))`, S = 1.025 (or 1). Recompute on render, theme or
  wallpaper change and after the item strip scrolls. Not on every focus move:
  parallax offsets (<= 20 px) are invisible through a 44 px blur.
- The blur twin is pre-blurred, half-resolution and dithered at build time
  (ASSETS.md). Zero runtime `filter`.
- Glass never nests visibly: app icons sit on the dock but are images, not glass.

### Shadow vocabulary

| Name | Value | Use |
|---|---|---|
| glass-drop | `0 18px 44px rgba(4,8,20,.34), 0 2px 6px rgba(4,8,20,.20)` | every glass face |
| icon-rest | `0 8px 20px rgba(4,8,20,.30)` | app icon image wrapper |
| text-lift | `0 1px 2px rgba(0,0,0,.30)` | text on glass |
| clock-air | `0 2px 16px rgba(0,0,0,.22)` | clock and date on raw wallpaper |

### Light, not rings

Focus is light: no white ring, no outline. The focused item gets (a) a lift,
(b) `.rim`, a 2 px top-left-weighted light border at opacity 1, (c) `.pool`, a
radial `--accent` glow (`radial-gradient(closest-side, accent 0%, transparent
100%)` at 55 % opacity, 340x120, centred under the icon's lower edge, painted on
the dock), (d) one sheen sweep. Every focus layer exists from render time and
only its `opacity`/`transform` changes.

## Shapes

Continuous rounded rectangles everywhere, radius roughly 13 % of the short side:
icons 34 px, thumbs 20 px, sheet 48 px, dock 56 px; pills and the orb are fully
round. No sharp corners, no circles cropped from third-party icons (Samsung icon
art is 512x423 and stays whole).

## Components

**App item** (`.tile` inside `#dock`): `.pool` (behind) + `.icon` (wrapper
264x218, radius 34, overflow hidden, holds the TV's `iconPath` image with
`object-fit: cover`, `.rim` and `.sheen` overlays) + `.name` label (28 px,
centred, ellipsis, preceded by a 16 px round pip in the colour of its key when
the app is PINNED[0..3]).
States: idle (label 80 %); focused (icon `translateY(-24px) scale(1.08)`, rim 1,
pool 1, label 100 %, sheen once); pressed (keydown armed: `translateY(-18px)
scale(1.03)`, 90 ms); failed (label replaced by "Start fehlgeschlagen" in
`#ffb4a8` for 5 s, full error also in `#msg`). Source tiles (only when
`SHOW_INPUTS`) render the input name (e.g. "HDMI 1", 44 px) on a tint-filled
icon box instead of an image.

**Settings orb** (`#orb`): 128 px round glass, authored inline SVG gear 52 px,
white 90 %, stroke 3 px (Lucide "settings" geometry, ISC). Focused: `scale(1.10)`,
rim, pool, and `#tip` fades in above it.

**Message pill** (`#msg`): glass pill, 26 px, 80 % white; `display:none` when
empty.

**Settings sheet** (`#sheet`): glass panel 1280x784, padding 56. Title
"Einstellungen" 44 px; right-aligned hint "Zurück schließt" 26 px 70 %. Three
rows, each a 28 px 80 % label above its control, 48 px between rows:
1. **Darstellung**: segmented control [Glas | Klassisch]; helper to its right
   (26 px, 70 %): "In „Klassisch“ öffnet Pfeil nach unten die Einstellungen."
2. **Hintergrund**: six thumbnails 176x99 with 22 px gaps, name below each
   (26 px): Morgen, Tag, Abendgold, Dämmerung, Nacht, Automatisch. Selected:
   name 100 % plus a 36 px white check badge (inline SVG, dark check) on the
   top-right corner. Focused: `translateY(-8px) scale(1.10)`, rim, pool.
3. **Effekte**: segmented [Voll | Reduziert]; helper: "Reduziert schaltet
   Parallaxe und Lichtreflexe ab."
Footer (not focusable): OpenLuis mark 40 px + "HomeShelf 0.3.0 · Ein Projekt
von OpenLuis" 26 px 70 %. Rows 2 and 3 are disabled (45 % opacity, skipped by
Up/Down) while the theme is Klassisch.

**Segmented control**: track pill 72 px high, `rgba(255,255,255,.10)` with rim;
segments 60 px high, padding 0 40 px. Selected = 92 % white fill, dark text.
Focused unselected = 22 % white fill + lift `scale(1.06)` + pool. Focused
selected = fill + lift + pool.

### Motion

| Token | Value | Applies to |
|---|---|---|
| ease-out | `cubic-bezier(0.22, 1, 0.36, 1)` | lifts, sheet in, parallax |
| ease-in | `cubic-bezier(0.64, 0, 0.78, 0)` | sheet out |
| ease-in-out | `cubic-bezier(0.65, 0, 0.35, 1)` | sheen, wallpaper crossfade |
| lift | 260 ms ease-out (transform) | icon, orb, segment, thumb |
| light | 200 ms ease-out (opacity) | rim, pool, label, tip |
| press | 90 ms ease-out | keydown armed |
| sheen | 720 ms ease-in-out, once, 60 ms delay | `.sheen` translateX -120 % to 120 % |
| parallax | 900 ms ease-out | `#wall` translateX = (i - (n-1)/2) * -10 px, clamped to +-20 |
| sheet | in 320 ms ease-out (opacity 0 to 1, translateY 24 to 0, scale .98 to 1); out 200 ms ease-in | `#sheet`; `#top`, `#msg`, `#dock`, `#orb` recede to opacity .25 (opacity only) |
| wall-fade | 1200 ms ease-in-out | Automatisch switching wallpaper |

Only `transform` and `opacity` animate. "Reduziert": no parallax (S = 1), no
sheen, no crossfade, every duration 120 ms. Held arrow keys retarget transitions
mid-flight; never queue animations.

## Do's and Don'ts

### Do:
- Do keep app order = colour-key order and the pip on each label.
- Do ship every glass face with blur twin + tint + rim + shadow; never one without the others.
- Do measure contrast per wallpaper and fix it with tint or scrim.
- Do keep the legacy stylesheet byte-identical and disable it, not override it.
- Do lazy-load thumbnails when the sheet opens.

### Don't:
- Don't use `backdrop-filter`, runtime `filter: blur()`, CSS grid, flex `gap`, `inset`, `aspect-ratio`, `:focus-visible`, ES2015+ syntax.
- Don't draw a white focus ring or outline in the Glas theme.
- Don't crop or redraw third-party app icons; don't generate logos.
- Don't put text below 26 px or tertiary text below 70 % white.
- Don't animate `box-shadow`, `background-position`, `width/height`, or gradients.
- Don't add a greeting, weather or other content the TV cannot source.

## Settings, persistence and keys

`localStorage` keys (all wrapped in try/catch like `stored()`; missing or invalid
values fall back to the default):

| Key | Values | Default |
|---|---|---|
| `homeshelf.theme` | `glass`, `legacy` | `glass` |
| `homeshelf.wallpaper` | `dusk`, `dawn`, `day`, `golden`, `night`, `auto` | `dusk` |
| `homeshelf.effects` | `full`, `reduced` | `full` |
| `homeshelf.focusAppId` | unchanged; never stores the orb | |

**Automatisch** picks by an approximate sun model for ~51°N (no network, no
location): day length `D = 12 + 4.1*cos(2π(doy-172)/365)` h; solar noon
`N = 12.5` + 1 h when DST is active (`new Date(y,0,1).getTimezoneOffset() >
now.getTimezoneOffset()`); sunrise `N - D/2`, sunset `N + D/2`. Night before
sunrise-1 h; dawn until sunrise+1.5 h; day until sunset-2 h; golden until
sunset+0.25 h; dusk until sunset+1.5 h; then night. Re-evaluated in `tick()`;
a change crossfades.

**Settings entry**: in Glas, the gear orb and Down anywhere on the shelf (a
single row, so Down has no other job). In Klassisch, Down only when it would
not move focus (the existing `setFocus` clamp leaves focus unchanged), which
keeps every existing legacy key behaviour and adds no pixel to legacy. No
extra remote keys are registered (Info/Tools are registrable but their presence
on this remote is unverified; Menu/Settings stay with the TV).

## Legacy theme ("Klassisch")

The current `<style>` block stays byte-identical, gains only `id="legacy-css"`,
and is the first stylesheet. When the theme is `glass`, `legacy-css` is
disabled (`sheet.disabled = true`); when `legacy`, the glass rules match
nothing. Legacy DOM (`#top`, `#live`, `#liveLabel`, `#grid`, `#msg`, `#keys`),
`render()` output, the live-window hole and the `#keys` legend stay exactly as
today in legacy. In legacy the settings sheet uses legacy vocabulary: solid
`#1c1d24`, radius 18, text `#f2f2f5`, focus `scale(1.08)` + `0 0 0 5px #fff`
ring, over `#veil` (full-screen `rgba(0,0,0,.6)`, legacy only). The live TV window (`SHOW_INPUTS`) is legacy-only; the glass theme skips
`showLive()` (known limitation, the feature is off today).

## Implementation contract

1. `<head>`: `<style id="legacy-css">` (byte-identical) then `<style id="glass-css">` then an inline bootstrap `<script>` that reads `homeshelf.theme`, sets `data-theme` (`glass|legacy`), `data-wall` (resolved id, `auto` already resolved), `data-fx` (`full|reduced`) on `<html>` and disables `legacy-css` for glass, all before `<body>` parses (no flash).
2. `glass-css`: an unscoped block that only hides new nodes (`#wall, #wall2, #dock, #orb, #tip, #sheet, #veil { display: none }`), then every other selector prefixed `html[data-theme="glass"]`, plus `html[data-theme="legacy"] #sheet…` rules for the legacy-styled sheet. Per-wallpaper tokens under `html[data-wall="<id>"]`.
3. Body order: existing legacy nodes first, unchanged; then `#wall` (+ `#wall2` for crossfades), `#dock` (`.glass` face + `.strip` of items), `#orb`, `#tip`, `#sheet`. In glass, `#top`, `#grid` and `#msg` are restyled, not duplicated; `#live`, `#liveLabel`, `#keys` are hidden.
4. `render()` branches: legacy builds exactly today's `.tile` DOM in `#grid`; glass builds dock items (`.tile` > `.pool`, `.icon` > img + `.rim` + `.sheen`, `.name` > `.pip` + text) in the dock strip. Theme switch = set attributes, toggle `legacy-css`, re-render, recompute `--gx/--gy`, rerun `setupColorKeys()`.
5. Focus model: `focus` indexes `tiles` plus, in glass, the orb as index `tiles.length`. `setFocus` never stores the orb in `homeshelf.focusAppId`.
6. State machine: `mode = "home" | "settings"`. Legacy home keys exactly as today, plus: Down that does not move focus opens settings. Glas home: Left/Right move along apps and orb (no wrap), Up does nothing, Down or OK on the orb opens settings. Settings: Up/Down move between enabled rows landing on the row's selected option; Left/Right move within a row (clamped); OK applies and persists immediately (live preview); Back (10009) closes settings and restores the previous home focus, it never exits from settings. Back in home exits as today. Colour keys launch in both modes.
7. OK guard: keep `enterArmed` exactly (arm on non-repeat keydown 13, act on keyup, reset on `visibilitychange`). Settings OK uses the same armed keyup path; opening or closing the sheet resets `enterArmed` so the press that opened it cannot also apply an option. (The brief's "INPUT_GUARD_MS" is read as this mechanism; no such constant exists in the code.)
8. Glass offsets: one `syncGlass()` sets `--gx/--gy` on each `.glass` from summed `offsetLeft/offsetTop`, called after render, theme/wallpaper/effects change and strip scroll.
9. Performance: at most 8 layers animating at once (old + new focus item: icon, rim, pool; plus `#wall`); no runtime `filter`; `will-change: transform` only on `#wall` and the dock icons; thumbnails load on first sheet open; wallpapers are swapped by changing `data-wall`, and `auto` preloads the next image 60 s before a switch.
10. Legacy proof, required before merge: (a) a script asserts the CSS text of `#legacy-css` equals the `<style>` content of `git show 37a0b4a:app/index.html`; (b) headless Chromium at 1920x1080 with a stub `tizen` (4 pinned apps, preview PNGs as `iconPath`) and a frozen `Date` renders the old file and the new file with `homeshelf.theme=legacy`; the pixel diff must be 0, at rest and with focus on each tile; (c) one on-TV check via `tools/tv_inspect.py` in both themes.
11. Version: bump `config.xml` and the footer to 0.3.0; INSTALL.md documents the settings entry (orb, Down at the edge).


## Build calibration (0.3.0)

The shipped assets set the measured `--base` values above. Contrast sampling
of the actual composited text regions requires tint alpha .34 for dusk, .50
for day, .42 for golden and .36 for dawn (night .28 remains unchanged).
These adjustments follow the 0.04-step contrast gate and never darken the
whole wallpaper. On 26 px sheet helpers and the close hint, 70% white still
fails 4.5:1 even at the permitted .50 tint ceiling on bright scenes. Those
texts and the message pill therefore use the existing solid white text token.
This is a deliberate accessibility exception to their secondary/tertiary
colour specification, preserving size, position, material and palette.
A failed app retains the normal 28 px app label and suppresses its light
pool for five seconds so the specified error colour remains readable.
The reduced-effects duration rule explicitly limits transition properties
to transform and opacity; setting duration alone would enable the CSS default
`all` on otherwise unanimated elements.

The verification harness and contrast results are in `tools/test_homeshelf.py`
and `dist/review/`. This fixed TV canvas has no mobile layout. Desktop
screenshots and synthetic Tizen tests do not replace the contract's future
on-TV check, which was intentionally excluded from this build request.
