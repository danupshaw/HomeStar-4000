# The Home Channel / HomeStar 4000+ roadmap

Baseline: v1.3.0 candidate. v1.2.0 user-confirmed: iPhone swipe, fan/ticker animation, camera addition/overflow, media addition, calendar changes, page selection/reorder and sports basic data.

## v1.3.0 implemented in source; live verification pending
- Per-user HA frontend storage with shared-by-default category settings, optional per-device overrides, explicit legacy migration, JSON export/restore and conflict checks. Verify real HA user-data storage and persistence across devices/HA restart, and test non-admin login isolation. Atomic compare-and-swap is not available in the frontend API; strengthen concurrency if a server integration is ever needed.
- Media: 18-player dense grid, scrolling long track titles; camera portrait density improvement.
- Sports: eight teams per set, labels, full years, logos, ESPN links, reordering, WNBA/NCAA season-type and directory fallbacks, live refresh. Confirm real ESPN Dream/NCAA results and live games; validate optional relay if needed.
- Font fallback for accented letters and punctuation.
- Lighting editor creation/import clarification; room mapping remains separate.
- LCARS connected-rail styling and active indicators. Continue evolving page-specific graphics and animations.

## Remaining roadmap
- Validate v1.3 on Mac, iPhone Companion and Android Fully Kiosk; test authenticated HA persistence, migration and scopes, restart, browser-data clearing, real ESPN live/last/next game coverage, media and camera density.
- More sophisticated LCARS subsystem-specific schematics, data-driven animations and distinct layouts, plus additional themes.
- Native Apple TV (tvOS) edition with Siri Remote navigation.
- Optional background music (decision deferred).
- Richer playback progress/transport and camera details if desired.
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
