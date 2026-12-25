# HomeShelf Glas – asset manifest

Companion to [DESIGN.md](../DESIGN.md). Only two kinds of asset are generated with
ChatGPT `image_gen`: the five wallpapers and the launcher icon. Everything else
is derived by script or drawn in CSS/SVG.

Locations:
- Shipping files: `app/assets/...` (packaged into the `.wgt`).
- Generator masters: `design-src/`, kept locally and not in this repository;
  `tools/make_wallpapers.py` needs them, the prompts are below.
  Keep each master as `design-src/wallpapers/wp-<id>-master.png` and record its
  prompt next to it (`impeccable embed-prompt` or a `.prompt.txt` sidecar).

## 1. Inventory and budget

| File (under `app/`) | Size | Format | Source | Budget |
|---|---|---|---|---|
| `assets/wallpapers/wp-dusk.jpg` (default) | 1920x1080 | JPEG baseline q84, 4:2:0 | generated W1 | <= 300 KB (hard cap 350) |
| `assets/wallpapers/wp-dawn.jpg` | 1920x1080 | same | generated W2 | <= 300 KB |
| `assets/wallpapers/wp-day.jpg` | 1920x1080 | same | generated W3 | <= 300 KB |
| `assets/wallpapers/wp-golden.jpg` | 1920x1080 | same | generated W4 | <= 300 KB |
| `assets/wallpapers/wp-night.jpg` | 1920x1080 | same | generated W5 | <= 300 KB |
| `assets/wallpapers/wp-<id>-blur.jpg` x5 | 960x540 (shown at 1968x1107) | JPEG baseline q80 | script from wallpaper | <= 60 KB (cap 120) |
| `assets/wallpapers/wp-<id>-thumb.jpg` x5 | 352x198 (shown at 176x99) | JPEG q78 | script | <= 25 KB |
| `assets/wallpapers/wp-auto-thumb.jpg` | 352x198 | JPEG q78 | script: five vertical bands, dawn to night | <= 25 KB |
| `icon.png` (replaces placeholder) | 512x423 | PNG, 256-colour quantised | generated I1 | <= 120 KB |
| `assets/fonts/inter-display-light-digits.woff2` | – | woff2 | Inter 4.1 (OFL), subset | <= 8 KB |
| `assets/fonts/inter-medium-latin.woff2` | – | woff2 | Inter 4.1 (OFL), subset | <= 40 KB |
| `assets/fonts/OFL.txt` | – | text | Inter licence | – |
| `assets/brand/openluis-mark-80.png` | 80x80 | PNG | resize of the OpenLuis mark | <= 10 KB |

Total new payload: about 1.9 MB typical, 2.4 MB worst case; the `.wgt` stays
under 2.6 MB.

Not raster (do these in CSS/SVG, never generate): glass sheen, rim and key light
(CSS gradients), accent light pool (CSS radial gradient), settings gear and check
badge (inline SVG, Lucide geometry, ISC), colour-key pips (CSS circles), scrim
(CSS radial gradient), frosted grain (dither noise baked into the blur twins).
App icons come from the TV (`iconPath`); never generate or redraw third-party
logos.

## 2. Wallpapers: "one place, five lights"

All five show the same generated alpine lake at different times of day, so
"Automatisch" literally shows the day passing. Generate W1 (Dämmerung) first
and approve it. Generate W2-W5 as edits with the approved W1 as the reference
image and the sentence: "Use the reference image as the scene: keep the exact
same landscape, camera position, horizon height, ridge silhouettes and
shoreline; change only time of day, light, sky, mist and colours as described."
If an edit drifts (different mountains, moved horizon), regenerate it from its
full prompt below; every prompt is self-contained. Request landscape 1536x1024.

Every wallpaper prompt is the four blocks SCENE + LIGHT (per wallpaper) +
COMPOSITION + STYLE, in that order, pasted as one prompt. The blocks are written
out in full in each prompt below so each can be copied alone.

### W1 – `wp-dusk` "Dämmerung" (DEFAULT)

```
Photograph of a remote high-alpine lake in a wide glacial valley, seen from the shore at eye level with a 35 mm lens, perfectly level horizon. The lake surface is completely still and mirrors the sky and the mountains. Behind the lake, three or four layers of mountain ridges recede into atmospheric haze. The ridgeline is low and gently varied with no single dominant or recognisable peak: it dips low across the left third and rises to its highest point, a broad shoulder with small snow patches, right of centre. A thin dark band of spruce forest lines the far shore. No foreground objects.

Light: blue hour, about 25 minutes after sunset. The sky is graded from deep indigo at the top through periwinkle blue to a thin band of soft rose and magenta glow just above the ridgeline on the right. A few very faint first stars only in the upper right. The ridges are layered blue-violet silhouettes, the farther ones paler with haze. A faint low mist lies along the far shore. The water mirrors the sky slightly darker, with a soft pale-rose reflection band below the right part of the ridge.

Composition: landscape frame 1536x1024. The far shoreline (horizon) sits at 54 percent of the image height from the top. The top-left area (left 45 percent, top 35 percent) is open, calm, evenly graded sky with no bright spots, no hard-edged clouds and no bright stars; a clock will be placed there. The bottom 40 percent is calm open water holding a soft reflection, free of objects, rocks, ripple patterns or bright highlights; a row of app icons will be placed there. The brightest part of the image is right of centre near the horizon, never in the top-left. The top and bottom 8 percent will be cropped away, so keep nothing important there.

Style: premium photographic landscape, as calm and refined as a high-end operating-system wallpaper. Natural colour, smooth tonal gradients in sky and water, soft atmospheric depth, gentle contrast, no clipped highlights, no crushed blacks, no HDR halos, no oversaturation, no vignette, no lens flare, no sun disc, no visible noise or grain. Do not include text, letters, numbers, logos, watermarks, signatures, frames, borders, people, animals, birds, boats, buildings, cabins, roads, bridges, signs, power lines, aircraft or contrails.
```

### W2 – `wp-dawn` "Morgen"

```
Photograph of a remote high-alpine lake in a wide glacial valley, seen from the shore at eye level with a 35 mm lens, perfectly level horizon. The lake surface is completely still and mirrors the sky and the mountains. Behind the lake, three or four layers of mountain ridges recede into atmospheric haze. The ridgeline is low and gently varied with no single dominant or recognisable peak: it dips low across the left third and rises to its highest point, a broad shoulder with small snow patches, right of centre. A thin dark band of spruce forest lines the far shore. No foreground objects.

Light: early morning just before sunrise. The sky is pale lilac-blue at the top, warming to soft peach and apricot near the horizon right of centre. Soft luminous mist drifts low over the water and between the ridge layers. The ridges are soft blue-grey; only the highest snowy shoulder on the right catches the first faint pink light. The water is pale and mirrors the peach and lilac tones. Airy, gentle, low contrast, but the top-left sky stays a medium lilac-blue, not white.

Composition: landscape frame 1536x1024. The far shoreline (horizon) sits at 54 percent of the image height from the top. The top-left area (left 45 percent, top 35 percent) is open, calm, evenly graded sky with no bright spots, no hard-edged clouds and no bright stars; a clock will be placed there. The bottom 40 percent is calm open water holding a soft reflection, free of objects, rocks, ripple patterns or bright highlights; a row of app icons will be placed there. The brightest part of the image is right of centre near the horizon, never in the top-left. The top and bottom 8 percent will be cropped away, so keep nothing important there.

Style: premium photographic landscape, as calm and refined as a high-end operating-system wallpaper. Natural colour, smooth tonal gradients in sky and water, soft atmospheric depth, gentle contrast, no clipped highlights, no crushed blacks, no HDR halos, no oversaturation, no vignette, no lens flare, no sun disc, no visible noise or grain. Do not include text, letters, numbers, logos, watermarks, signatures, frames, borders, people, animals, birds, boats, buildings, cabins, roads, bridges, signs, power lines, aircraft or contrails.
```

### W3 – `wp-day` "Tag" (the light one)

```
Photograph of a remote high-alpine lake in a wide glacial valley, seen from the shore at eye level with a 35 mm lens, perfectly level horizon. The lake surface is completely still and mirrors the sky and the mountains. Behind the lake, three or four layers of mountain ridges recede into atmospheric haze. The ridgeline is low and gently varied with no single dominant or recognisable peak: it dips low across the left third and rises to its highest point, a broad shoulder with small snow patches, right of centre. A thin dark band of spruce forest lines the far shore. No foreground objects.

Light: clear late-morning daylight with a few thin, soft, high cirrus streaks on the right. The sky is a deep clear blue at the top, lighter azure towards the horizon, never white. Lower slopes dark green forest, upper ridges grey rock, small bright snow patches on the right shoulder. The water is deep teal-blue, darker towards the bottom of the frame, mirroring the ridges with slight softness. Bright and fresh but restrained: the top-left sky stays a medium-deep blue so white text over it remains readable.

Composition: landscape frame 1536x1024. The far shoreline (horizon) sits at 54 percent of the image height from the top. The top-left area (left 45 percent, top 35 percent) is open, calm, evenly graded sky with no bright spots, no hard-edged clouds and no bright stars; a clock will be placed there. The bottom 40 percent is calm open water holding a soft reflection, free of objects, rocks, ripple patterns or bright highlights; a row of app icons will be placed there. The brightest part of the image is right of centre near the horizon, never in the top-left. The top and bottom 8 percent will be cropped away, so keep nothing important there.

Style: premium photographic landscape, as calm and refined as a high-end operating-system wallpaper. Natural colour, smooth tonal gradients in sky and water, soft atmospheric depth, gentle contrast, no clipped highlights, no crushed blacks, no HDR halos, no oversaturation, no vignette, no lens flare, no sun disc, no visible noise or grain. Do not include text, letters, numbers, logos, watermarks, signatures, frames, borders, people, animals, birds, boats, buildings, cabins, roads, bridges, signs, power lines, aircraft or contrails.
```

### W4 – `wp-golden` "Abendgold" (the warm one)

```
Photograph of a remote high-alpine lake in a wide glacial valley, seen from the shore at eye level with a 35 mm lens, perfectly level horizon. The lake surface is completely still and mirrors the sky and the mountains. Behind the lake, three or four layers of mountain ridges recede into atmospheric haze. The ridgeline is low and gently varied with no single dominant or recognisable peak: it dips low across the left third and rises to its highest point, a broad shoulder with small snow patches, right of centre. A thin dark band of spruce forest lines the far shore. No foreground objects.

Light: golden hour. The sun has just slipped behind the highest shoulder on the right; it is not visible, but a warm amber-gold glow and soft haze fill the right third of the sky above the ridge. The sky grades from dusky teal-blue in the top-left to amber and gold at the right horizon. The ridges are warm bronze and plum silhouettes with a thin golden rim light on their crests. The water mirrors the amber glow on the right and deep plum-blue shadow on the left. The top-left stays a darker teal-blue.

Composition: landscape frame 1536x1024. The far shoreline (horizon) sits at 54 percent of the image height from the top. The top-left area (left 45 percent, top 35 percent) is open, calm, evenly graded sky with no bright spots, no hard-edged clouds and no bright stars; a clock will be placed there. The bottom 40 percent is calm open water holding a soft reflection, free of objects, rocks, ripple patterns or bright highlights; a row of app icons will be placed there. The brightest part of the image is right of centre near the horizon, never in the top-left. The top and bottom 8 percent will be cropped away, so keep nothing important there.

Style: premium photographic landscape, as calm and refined as a high-end operating-system wallpaper. Natural colour, smooth tonal gradients in sky and water, soft atmospheric depth, gentle contrast, no clipped highlights, no crushed blacks, no HDR halos, no oversaturation, no vignette, no lens flare, no sun disc, no visible noise or grain. Do not include text, letters, numbers, logos, watermarks, signatures, frames, borders, people, animals, birds, boats, buildings, cabins, roads, bridges, signs, power lines, aircraft or contrails.
```

### W5 – `wp-night` "Nacht" (the dark one)

```
Photograph of a remote high-alpine lake in a wide glacial valley, seen from the shore at eye level with a 35 mm lens, perfectly level horizon. The lake surface is completely still and mirrors the sky and the mountains. Behind the lake, three or four layers of mountain ridges recede into atmospheric haze. The ridgeline is low and gently varied with no single dominant or recognisable peak: it dips low across the left third and rises to its highest point, a broad shoulder with small snow patches, right of centre. A thin dark band of spruce forest lines the far shore. No foreground objects.

Light: clear moonless night. Deep navy sky with a fine, subtle field of small stars, denser towards the upper right. A soft green-to-teal aurora ribbon arcs gently across the upper right third of the sky, with a faint violet upper edge; its reflection glows faintly in the still water on the right. The ridges are near-black blue silhouettes with faint starlight on the snow patches. Very dark overall but rich deep blues, not crushed black. The top-left is dark sky with only sparse, faint stars and no aurora.

Composition: landscape frame 1536x1024. The far shoreline (horizon) sits at 54 percent of the image height from the top. The top-left area (left 45 percent, top 35 percent) is open, calm, evenly graded sky with no bright spots, no hard-edged clouds and no bright stars; a clock will be placed there. The bottom 40 percent is calm open water holding a soft reflection, free of objects, rocks, ripple patterns or bright highlights; a row of app icons will be placed there. The brightest part of the image is right of centre near the horizon, never in the top-left. The top and bottom 8 percent will be cropped away, so keep nothing important there.

Style: premium photographic landscape, as calm and refined as a high-end operating-system wallpaper. Natural colour, smooth tonal gradients in sky and water, soft atmospheric depth, gentle contrast, no clipped highlights, no crushed blacks, no HDR halos, no oversaturation, no vignette, no lens flare, no sun disc, no visible noise or grain. Do not include text, letters, numbers, logos, watermarks, signatures, frames, borders, people, animals, birds, boats, buildings, cabins, roads, bridges, signs, power lines, aircraft or contrails.
```

## 3. Launcher icon

### I1 – `icon.png` (replaces the grey placeholder; Samsung TV icon spec 512x423)

Justified: it is what the owner sees in the Smart Hub bar on every return.
Request a square 1024x1024 image, then centre-crop to 1024x846 and resize to
512x423.

```
A minimal, photoreal 3D render of a single floating shelf made of thick clear frosted glass, seen slightly from above, centred in a square frame. Four small rounded-rectangle tiles of tinted glass stand upright on the shelf in a row, tinted from left to right soft red, soft green, warm yellow and soft blue, each translucent with a bright specular edge on its top-left. The shelf's front edge catches a thin line of light and shows a faint reflection of the tiles. Soft light from the top left, a gentle shadow below the shelf. Background: a smooth deep twilight gradient from periwinkle blue at the top to deep indigo at the bottom, with a faint rose glow low on the right. Keep the shelf and tiles inside the central 70 percent of the frame with generous empty margins, and keep the top and bottom 9 percent free of anything important because they will be cropped. Clean, premium, calm, like a high-end operating-system app icon. No text, no letters, no logos, no symbols on the tiles, no watermark, no frame, no border.
```

Check after generation: readable at 120 px wide (the size Smart Hub shows),
tiles not merged into a blob. If they merge, regenerate with "larger tiles,
shorter shelf"; keep exactly four tiles (they stand for the four colour keys).

## 4. Post-processing (script, Pillow; write it as `tools/make_wallpapers.py`)

Use the system Python with Pillow (the repo `.venv` has none). Per wallpaper id:
1. Master `design-src/wallpapers/wp-<id>-master.png` (1536x1024) -> centre crop
   1536x864 (80 px off top and bottom) -> resize to 1920x1080 with LANCZOS.
2. Add monochrome Gaussian noise, sigma 1.2 (0-255 scale), to break gradient
   banding on the 8-bit panel. Save `wp-<id>.jpg`: baseline (not progressive),
   quality 84, subsampling 4:2:0, no EXIF/ICC beyond sRGB. If > 300 KB, step
   quality down to 80; never below 78.
3. Blur twin from the saved 1920x1080: resize to 960x540 (LANCZOS) ->
   `GaussianBlur(radius=22)` (~44 px at full size) -> saturation x1.12 ->
   brightness x1.04 -> noise sigma 2.0 -> `wp-<id>-blur.jpg`, baseline q80.
4. Thumb: 1920x1080 -> 352x198 LANCZOS -> `wp-<id>-thumb.jpg`, q78.
5. `wp-auto-thumb.jpg`: five equal vertical bands (70/70/70/71/71 px) taken from
   the same x-range of the dawn, day, golden, dusk, night thumbs, in that order.
6. Print each file's size and the mean sRGB colour of the full wallpaper; copy the
   mean into the wallpaper's `--base` token in DESIGN.md and the CSS.

Icon: crop/resize as above, quantise to 256 colours (`Image.quantize(256,
dither=FLOYDSTEINBERG)`), save PNG optimised.

Fonts: download Inter 4.1 from the rsms/inter GitHub release (pin the tag),
then `pyftsubset` (fonttools):
- `InterDisplay-Light.ttf --unicodes=U+0020,U+0030-003A --layout-features=tnum,kern --flavor=woff2`
- `Inter-Medium.ttf --unicodes=U+0020-007E,U+00A0-00FF,U+2013-2014,U+2018-201E,U+2026,U+00B7 --layout-features=kern,liga,calt,tnum,case --flavor=woff2`
Copy `OFL.txt` alongside. If download or fonttools is not available, stop and
report; do not substitute a web font URL (the TV must work offline).

## 5. Acceptance checks for the images

Run on the final 1920x1080 JPEGs and blur twins (script, numbers in the report):
- Horizon within 540-620 px from the top; ridge silhouettes of W2-W5 visually
  match W1 when overlaid at 50 % (same place; small drift is acceptable).
- Clock zone (x 0-900, y 0-420): mean relative luminance <= 0.30 (W3 Tag
  <= 0.40), no pixel cluster above 0.85.
- Dock zone in the blur twin (x 258-1662, y 668-984 at full scale): mean relative
  luminance <= 0.35 before tint.
- Contrast gate from DESIGN.md (white on tint-composited blur twin) passes for
  every text box; otherwise adjust `--tint`/`--scrim`, not the image.
- Visual: no text-like scribbles, no objects in the water, no watermark, no
  visible banding after JPEG on a dark gradient (inspect at 100 %).
- Sizes within the budget table; whole `.wgt` < 2.6 MB.
