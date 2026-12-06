# The Home Channel / HomeStar 4000+ roadmap

Baseline: v1.5.0 candidate. User confirmed v1.4.0 rich media controls, sorting, sports links, relay + TeamTracker and improved LCARS; remaining visual refinements addressed below. v1.3.0 user-confirmed: shared settings connected for their HA account; sports data for WNBA/NCAA, team logos and game links; lighting group editor; media additions. v1.2.0 user-confirmed iPhone swipe, fan/ticker animation, cameras and overflow, calendar, page ordering and basic sports data.

## v1.4.0 implemented; live verification pending
- Settings synchronization section at bottom; counts for shared/device categories and spaced rows; floating save/sync buttons on all five editors. Keep v1.3 per-user storage, device overrides, legacy migration, backup/export/restore, and best-effort conflict checks.
- Remove light-name bullets. Preserve room/group semantics and native HA registry.
- Reorder selected media players/cameras and sports teams by pointer drag or accessible arrows. Existing selected order and scope retained. Media and camera selection/order save immediately.
- Sports: ten rows in classic landscape when names fit, eight in portrait/LCARS or long-name layouts; no font-size reduction or scrolling team names; team clubhouse links plus last/next game links. Primary HA ESPN relay, optional matching TeamTracker sensors on failure/missing data, direct ESPN fallback, retain last valid cache with stale indicator, source and last-update tooltip. Tests exercise recovery and stale sensor rejection; actual live sports coverage and provider freshness still need device testing. ESPN relay already installed and user-confirmed working; eight TeamTracker entries configured. A TeamTracker event is not a complete schedule.
- Media: detailed on-demand player card with album artwork, track/artist/album, progress/time, seek, transport, volume/mute, shuffle/repeat, input, grouping where supported, Music Assistant queue and media tree/playlist browsing, explicit playable-item controls where exposed. Keep 18-player grid and native controls. Optional Active Player page disabled by default. Verify capability exposure, actual Music Assistant players, queue responses and commands on live devices. Do not assume Denon installed (planned 2027 purchase).
- LCARS: preserve functional sidebar, subsystem labels, page palettes and status metrics; true curved elbow shapes, live status flow, HVAC thermal paths, lighting room pathways, speed-linked fans, calendar event counts, media status/routing indicators, camera activity on reliably device-associated motion sensors, humidity gauge and sports status. Further subsystem-specific schematics and Master Systems Display remain future refinements; do not invent readings.
- WeatherStar Classic current conditions: support exact upstream WS4KP animated GIFs from locally installed personal-use asset pack, correct condition/day-night mappings and built-in fallback on missing assets or disabled motion. No third-party icons or fonts redistributed; TWC Classics downloads are restricted to personal projects. Public distribution needs separate asset permission or independently authored substitutes.
- Persistent configurable dashboard shortcut after page number across all pages/themes and portrait/kiosk; detect a unique HA dashboard with `mdi:home-heart` when allowed, otherwise configurable internal path and native MDI icon. Explicit empty path disables. Preserve playback/page controls. Verify with real HA dashboard registry and iPhone/tablet.

## v1.5.0 — implemented, live verification pending
- LCARS alignment, spacing, centered branding and home shortcut; Environment and External Atmo labels; compact climate display with all ten configured landscape zones in a simulated fit test; active-only thermal indicator integrated into HVAC status, not decorative idle paths.
- Entities section navigation and camera/player sorting popups; preserve ordering and immediate saves.
- Sports page size configurable from 1–10, dynamic row heights, centered team identity, no normal league/provider subtitle, hover/focus-only link underlining. Keep stale/unavailable warning and provenance tooltip.
- Media control density and responsive fitting, supported power controls, separate queue/media library panel with its own scrolling when needed. Native fallback retained.
- Dashboard and icon dropdowns populated from HA dashboard registry plus common MDI icons; native picker where available, respect admin visibility, preserve existing paths and support registered custom icon prefixes.

## Still to verify live
- Test per-user HA preference persistence across Mac, iPhone Companion and Android Fully Kiosk, non-admin login isolation, browser-data clearing, restart, and local scopes. Atomic compare-and-swap is not available in the frontend API; strengthen concurrency if a server integration is needed.
- Verify actual sports fallback and live updates, more league coverage, long team names and links, 10-row classic layout with original font, camera/media order persistence, floating save at scroll positions, weather asset installation, and capability-dependent media controls. No live configuration/device writes by the development session.

## Deferred to later releases
- Dedicated sports game-detail popup with sport-specific live graphics, clock/period, possession/field position, baseball bases, records, standings and broadcast details as supported.
- Rich camera-detail popup: actual snapshot freshness, availability, motion/person/vehicle detection, recording status, manual refresh, HD/SD and full-screen live view; optional doorbell/motion slideshow interruption. Avoid unnecessary continuous streaming.
- More sophisticated LCARS subsystem graphics, distinct layouts, Master Systems Display and additional themes.
- Moon phases: optional astronomy section or weather-page tile/ticker using HA moon phase entity or accurately computed local phase. Map the existing First-Quarter.gif, Full-Moon.gif, Full-Moon-Degraded.gif, Last-Quarter.gif and New-Moon.gif in the personal weather folder; do not invent waxing/waning crescent or gibbous icons. Review appropriate phase mapping and asset rights; no redistribution.
- Modern Home Assistant theme: sleek dark/light variants with rounded Bubble Card-inspired navigation, Mushroom-style state chips, restrained glass/flat surfaces, generous but efficient spacing, native HA icons and typography; keep all page data and controls, per-device theme preferences, motion and kiosk support. Provide concept designs before implementation.
- Native Apple TV (tvOS) edition with Siri Remote navigation.
- Optional background music (decision deferred).
- Prioritize Marketplace/HACS-compatible packaging and versioned releases so users can install and update HomeStar through their HA marketplace after GitHub updates, without manual JS copying. Validate repository visibility/authentication, supported release metadata/tags, resource cache invalidation, rollback, migration from manual installs, and asset licensing. Existing installations retain preferences. Do not publish private config.
- Broader sports catalog and providers if ESPN coverage proves incomplete.

## Public release — guided ESPN relay installation
- Make relay setup a first-class installation option: automatic provisioning during initial setup or administrator-authorized GUI action (recommended when sports enabled), with skip for frontend-only installations.
- Investigate a companion HA integration with a native config flow and managed, allowlisted ESPN requests; prefer supported backend registration over silently editing configuration.yaml from dashboard. Determine appropriate Marketplace/HACS packaging before public distribution.
- Detect/reuse existing manually configured relay or offer explicit migration; avoid duplicate actions, preserve other configuration, connection test, status, retry, update/removal. No API key or separate server required. Preserve TeamTracker and direct ESPN fallbacks; explain restart and admin approval before changes.
- Acceptance: enable relay without hand-editing YAML, no unsolicited configuration changes or broad network proxy permissions.

## Future themes
- Modern Home Assistant — sleek rounded/compact dashboard, Bubble/Mushroom-inspired (planned)
- WeatherStar-inspired (existing default)
- Star Trek: TNG LCARS (fourth iteration; continuing refinement)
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
