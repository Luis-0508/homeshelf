# Product

<!-- impeccable:product-schema 1 -->

Lines marked *(inferred)* are assumptions.

## Platform

web

Tizen 4.0 TV web app (`.wgt`), Chromium M56 engine, fixed 1920x1080 viewport.

## Users
One household: the owner and whoever sits on the sofa. They use it from about
3 m away with the Samsung remote only (arrows, OK, Back, colour keys). No mouse,
no touch, no keyboard. Typical scene: living room in the evening, room lights
low, the TV is the brightest object in the room *(inferred)*.

## Product Purpose
HomeShelf is a personal launcher that replaces the Smart Hub clutter of a 2018
Samsung UE43NU7099 with a calm home screen: clock, date and the four apps that
are actually used (YouTube, Joyn, Netflix, Disney+). Success: the user reaches
the wanted app in one or two key presses and the screen feels like it belongs
to a premium device.

## Positioning
A signed web app that runs where the popular launcher hacks cannot (no shell,
no web service on this TV). It is cold-started after every app, so it must
start instantly and remember its own state.

## Operating Context
- Opened from the Smart Hub bar; Home key stays with Samsung (not registrable).
- Launching an app terminates HomeShelf; every return is a cold start.
- Colour keys red/green/yellow/blue (403-406) launch the pinned apps directly.
- OK launches on keyup only after this page saw the keydown (`enterArmed`).
- Back on the home screen exits the app.
- Live TV / HDMI preview exists in code but is switched off (`SHOW_INPUTS = false`).

## Capabilities and Constraints
- Engine: Chromium M56. No `backdrop-filter`, no flex `gap`, no `inset`, no
  `aspect-ratio`, no `:focus-visible`, no CSS grid (M57+), no variable fonts.
  Custom properties, flexbox, `filter`, woff2 and `font-feature-settings` work.
- Weak 2018 TV GPU: animate only `transform` and `opacity`; no runtime blur.
- Plain CSS, ES5 JavaScript, single `index.html`; assets ship inside the `.wgt`
  (target well under 3 MB).
- App icons come from the TV (`iconPath`, Samsung spec 512x423). Third-party
  logos are never redrawn or generated.
- Persistence: `localStorage` (`homeshelf.*` keys).
- Two themes: the existing look stays available unchanged as "Klassisch"
  (legacy); the new default is a Liquid Glass / visionOS-style theme with a
  wallpaper choice.

## Brand Commitments
- UI language German; code, docs, file names English.
- Requested by the owner: theme switcher, legacy kept, new default in the
  Apple visionOS / iOS 26 "Liquid Glass" feel, generated wallpapers, wallpaper
  setting.
- OpenLuis attribution ("Ein Projekt von OpenLuis" with the OpenLuis mark) in
  the info area, per the owner's standing rule *(inferred to apply here)*.

## Evidence on Hand
- Pinned app IDs and measured behaviour: `app/index.html`, `docs/PLATFORM.md`.
- Launcher icon: `app/icon.png` (512x423, generated).
- OpenLuis mark: `app/assets/brand/openluis-mark-80.png`.
- No real photography exists; wallpapers are generated and must not imitate a
  recognisable real place or Apple's own environments.

## Product Principles
1. One press to the app. Decoration never adds a step or delays the first frame.
2. Legible from the sofa: nothing under 26 px, the clock readable at a glance.
3. Calm by default: a home screen you leave running without it nagging.
4. Honest to the hardware: effects are faked cheaply and degrade gracefully.
5. The old look stays one setting away, pixel for pixel.

## Accessibility & Inclusion
10-foot UI: min 26 px text, labels 28 px, focus visible from 3 m without relying
on colour alone, white text at >= 3:1 on large labels and >= 4.5:1 on 26 px text.
A "Reduziert" effects setting turns off parallax and sheen.
