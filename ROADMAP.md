# The Home Channel / HomeStar 4000+ roadmap

Baseline: v1.3.0 candidate. v1.2.0 user-confirmed: iPhone swipe, fan/ticker animation, camera addition/overflow, media addition, calendar changes, page selection/reorder and sports basic data.

## v1.3.0 implemented in source; live verification pending
- Per-user HA frontend storage with shared-by-default category settings, optional per-device overrides, explicit legacy migration, JSON export/restore and conflict checks. Verify real HA user-data storage and persistence across devices/HA restart, and test non-admin login isolation. Atomic compare-and-swap is not available in the frontend API; strengthen concurrency if a server integration is ever needed.
- Media: 18-player dense grid, scrolling long track titles; camera portrait density improvement.
- Sports: eight teams per set, labels, full years, logos, ESPN links, reordering, WNBA/NCAA season-type and directory fallbacks, live refresh. Confirm real ESPN Dream/NCAA results and live games; validate optional relay if needed.
- Font fallback for accented letters and punctuation.
- Lighting editor creation/import clarification; room mapping remains separate.
- LCARS connected-rail styling and active indicators. Continue evolving page-specific graphics and animations.

## v1.4.0 — planned; begin after v1.3.0 live feedback

- Sports: optional TeamTracker sensor integration, with explicit entity/team mapping or reliable matching by league and team ID. Use its live/current game details alongside ESPN schedule history, not as a replacement for last/next game data. Distinguish PRE, IN, POST, BYE and NOT_FOUND; show provenance/freshness, handle missing/stale sensors and keep the ESPN fallback. User installed eight TeamTracker entries; seven currently have game data and Georgia Tech reports no competition in the queried window. Verify live behavior and optional ESPN relay after HA restart.
- Media: implement the richer on-demand HomeStar media detail/control card; preserve the compact 18-player overview. Include larger artwork, track/artist/album, playback progress and remaining time, seek, previous/next, play/pause, volume/mute, shuffle/repeat, input/source and playback service, grouping/multiroom where supported, optional active-player screen and Music Assistant queue/playlist browsing. Capability-aware controls only; verify actual integrations and permissions. Do not assume Denon hardware is installed (planned 2027 purchase).
- LCARS: implement data-driven subsystem-specific graphics and animations using actual HA values: thermal flow for HVAC heating/cooling, lighting power paths, fan speed schematics, door/lock status, media progress/routing, camera detection indicators where available, calendar timeline, weather gauges, sport-specific diagrams where data exists. Respect motion preferences and preserve existing functional sidebar/navigation and page palettes. Explore a master systems display without inventing readings.
- Scope gate: collect user feedback from installed v1.3.0 before beginning implementation; preserve migration and per-user/device synchronization.

## Deferred to later releases (no implementation in v1.4.0)
- Dedicated game-detail popup with sport-specific live visuals, clock/period, possession/field position, baseball bases, standings, records and broadcast details as supported.
- Richer camera detail popup: actual snapshot freshness, availability, last motion/person/vehicle detection, recording status, manual refresh, HD/SD and full-screen live view; optional doorbell/motion slideshow interruption. No unnecessary continuous streaming.

## Remaining roadmap
- Validate v1.3 on Mac, iPhone Companion and Android Fully Kiosk; test authenticated HA persistence, migration and scopes, restart, browser-data clearing, real ESPN live/last/next game coverage, media and camera density.
- More sophisticated LCARS subsystem-specific schematics, data-driven animations and distinct layouts, plus additional themes.
- Native Apple TV (tvOS) edition with Siri Remote navigation.
- Optional background music (decision deferred).
- Media detail controls prioritized in v1.4.0; dedicated camera detail popup deferred as above.
- Marketplace/HACS packaging, versioned releases, rollback and simplified opt-in updates; formal GitHub release tags and licensing review.
- Broader sports catalog and providers if ESPN coverage proves incomplete.

## Future themes
- WeatherStar-inspired (existing default)
- Star Trek: TNG LCARS (third iteration; continuing refinement)
- The Lord of the Rings
- Studio Ghibli
- OutKast: ATLiens
- Calvin and Hobbes
- The Great Wave off Kanagawa
- R. Land (Atlanta street-art inspired)
- Firefly / Serenity
- The Legend of Zelda (original NES)
- Super Mario Bros. (original NES)
- Super Mario Bros. 3 (NES)
- ESPN SportsCenter

Review third-party assets, fonts, naming and service terms before public distribution.
