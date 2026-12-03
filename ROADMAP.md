# The Home Channel / HomeStar 4000+ roadmap

Baseline: v1.2.0. This is a feature release with local regression testing; actual iOS/Android, HA camera/calendar/media and sports access still need on-device validation.

## v1.2.0 — implemented, awaiting live verification

- BUG-001/002: iPhone Companion app ticker and fan animations did not move; Android Fully Kiosk worked. The old CSS disabled animations when the device reported reduced motion. Added HomeStar motion modes (On by default, Follow device, Off), compositor/SVG fixes and simulated reduced-motion regression tests. Real iPhone validation pending; the reduced-motion setting is a plausible cause, not confirmed on the phone.
- BUG-003: inconsistent page vs dashboard-view swipes. Dashboard-level `swipe_nav.enable: false` retained; local touch gesture handling locks to horizontal vs vertical, stops bubbling to parent handlers, avoids controls and ignores pinch gestures. Explicit tabs remain available. Native app/OS edge gestures and capture-phase handlers cannot be guaranteed by a web card. Test both mobile apps.
- Multi-calendar selection and 1–5 days, including today; existing single-calendar selection migrates automatically. Individual API failures do not hide other calendars' events.
- Camera and media selection autosave; retain existing settings. Camera display up to 12 per grid, three-minute snapshot buckets; media display up to 10 per grid, artwork, track, artist, album and status, native controls on tap. Overflow available through next/previous sets without scrolling.
- Current Weather: ceiling and feels-like rows removed; existing weather location and animated icons retained.
- Sports: local team-name/abbreviation catalog, remote directory when available, manual abbreviation, optional HA REST relay for browser network/CORS issues. Live data access and coverage still need verification; no teams assumed.
- LCARS: nine subsystem treatments, page-specific accent palettes, navigable rail, actual counts/labels and detailed styled layouts. More design refinements anticipated.
- Lighting Groups and Room Mapping: separate views, existing YAML definitions used as defaults; native membership read-only, virtual memberships editable; save validates overlaps and merges with other settings. No HA entity registry edits.
- Page enable/disable and reorder: user confirmed v1.1 behavior; regression retained.

## v1.3.0 — Shared configuration persistence (priority)

- Make Home Assistant the authoritative, persistent source for shared HomeStar configuration: lighting fixture groups, room mappings, climate sensor assignments, calendar selections and day count, camera selections, media player selections, sports teams, and other shared entity assignments.
- Keep device-specific presentation preferences browser-local: theme, scan lines, ticker speed, clock format, animation preference, and page visibility/order. Refreshing or clearing browser site data must not erase shared configuration.
- Preserve existing YAML defaults and migrate previously saved browser-local configuration without silently overwriting newer shared settings. Provide a migration preview/conflict resolution for differing device configurations, and backup/export/restore before migration.
- Design a supported, authenticated HA storage mechanism with appropriate permissions, validation, atomic updates or concurrency protection, and visible save/error status. Do not edit HA's internal storage files directly. Verify synchronization between devices, persistence after HA restart and browser site-data clearing, and rollback.
- Preserve existing fixture definitions and room mappings; do not modify actual HA areas, devices or native group membership. Keep device-local preferences separate from shared data.

## Next work

- Confirm iPhone Companion animation and swipe behavior; test Android Fully Kiosk, Safari, live camera streams, metadata and calendar integrations. Verify sports API connectivity (optional HA REST relay).
- More LCARS visual refinement, distinct subsystem graphics and animations; additional themes from list below.
- Native Apple TV (tvOS) edition with Siri Remote navigation and controls.
- Optional background music (decision deferred).
- Settings export/import for moving device-specific preferences between browsers; shared configuration persistence is prioritized in v1.3.0 above.
- GitHub deployment: source and documentation are in the private repository; formal release tags, publishable assets and distribution licensing remain pending.
- Marketplace/HACS distribution and simplified software updates: versioned releases, rollback, compatibility checks and optional updates. See `docs/UPDATE-PLAN.md`.
- Richer playback progress, optional transport controls and camera details if desired.

## Theme ideas

- WeatherStar-inspired (existing default)
- Star Trek: The Next Generation (LCARS) — second iteration in v1.2.0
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

Review third-party assets, fonts, naming and service terms before public distribution.
