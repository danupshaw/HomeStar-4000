# The Home Channel / HomeStar 4000+ roadmap

Baseline: v1.1.0. Implemented features below are first-pass builds; remaining work is not scheduled.

## v1.1.1 — Next change list

- BUG-001: Weather ticker does not scroll in the iPhone Home Assistant Companion app; works in Fully Kiosk on Android. Investigate WebKit and reduced-motion settings; compare Safari with the Companion app.
- BUG-002: Fan icons do not spin in the iPhone Home Assistant Companion app; work in Fully Kiosk on Android. Investigate shared animation behavior with BUG-001; preserve the existing Android behavior.
- BUG-003: Horizontal swipes inconsistently move HomeStar pages or switch Home Assistant dashboard views. Disable dashboard-view swiping within HomeStar only; preserve explicit tab navigation and interactive controls. Live inspection confirmed the installed v1.0.0 dashboard lacked the dashboard-level swipe restriction. Verify the supplied v1.1.0 configuration before changing gesture handling.

These are recorded issues only; no fixes are applied in this documentation update.

## v1.1 — Tablet swipe navigation (patch implemented; device verification pending)
- Reported behavior: horizontal swipes on the HomeStar display switch Home Assistant dashboard views (HomeStar/Data, Settings, Entities) rather than cycling through the five slideshow screens.
- Expected behavior: swiping left or right on the HomeStar display moves to the next or previous slideshow screen without changing dashboard views. Preserve explicit tab navigation, entity taps, toggles, popups, vertical scrolling, and desktop keyboard navigation.
- Investigate gesture interception by the Home Assistant frontend or installed swipe-navigation extensions; verify on the actual tablet in the Companion app and/or browser. Installed hass-swipe-navigation v1.16.3 was confirmed. Added per-dashboard swipe_nav.enable=false and pointer handling; actual tablet verification remains.

## Features and distribution
- Now Playing: v1.1 initial artwork, track, artist, album, player selection and volume/play-pause implemented; playback progress and richer transport controls remain future.
- Cameras: v1.1 selectable snapshots and native live view implemented; verify streams and snapshot caching in HA.
- Native Apple TV (tvOS) edition, with Siri Remote navigation and controls.
- Graphical fixture-group and room mapping editor.
- Interchangeable theme engine: v1.1 registry and scoped CSS implemented; first LCARS-inspired theme. More themes and refinements planned.
- Optional background music.
- GitHub deployment: version-controlled repository, documented setup, regression tests, versioned releases, and a repeatable release/update workflow. Review redistribution permissions before bundling third-party assets or fonts; v1.0.0 and v1.1.0 release file trees committed to the private GitHub repository; formal GitHub releases and Marketplace distribution remain pending.
- Home Assistant Marketplace/HACS distribution and simplified updates: publish stable releases, versioned resource URLs, backup/rollback and opt-in updates; evaluate HACS packaging and automated release checks.
- Sports Scores and Sports settings: v1.1 first pass with ESPN schedule provider; verify real API access, schema and offseason behavior.
- Current Weather: v1.1 first pass with animated weather SVG.
- Page enable/disable and drag ordering: v1.1 implemented; tablet testing pending.

## Theme ideas
- WeatherStar-inspired (existing default)
- Star Trek: The Next Generation (LCARS) — v1.1 first-pass implementation
- The Lord of the Rings
- Studio Ghibli
- OutKast: ATLiens
- Calvin and Hobbes
- The Great Wave off Kanagawa
- R. Land (Atlanta street-art inspired)
- Firefly / Serenity
- The Legend of Zelda (NES, original)
- Super Mario Bros. (NES, original)
- Super Mario Bros. 3 (NES)
- ESPN SportsCenter

Theme design should preserve core controls and data while supporting distinct typography, graphics, menus, icons, ticker and transitions. Review asset licensing before public distribution.
