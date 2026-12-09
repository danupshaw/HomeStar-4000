# HomeStar roadmap

## v1.9.0 testing candidate — direct-link distribution

- Marketplace dashboard package with a registered community dashboard strategy, automatic discovery and graphical setup, six existing views plus Credits and manual-install migration.
- Optional separate [HomeStar Companion](https://github.com/danupshaw/HomeStar-4000-Companion) integration: restricted ESPN relay, bounded shared cache, GUI setup, compatible with previous manually configured relays. Existing TeamTracker and direct ESPN fallbacks remain.
- Optional authentic asset installer: direct pinned upstream downloads via Companion with administrator consent, local status, no overwrite, and built-in fallbacks. Validate live download/install and asset rights before stable release.
- Versioned release workflow, validation workflows, privacy review, public documentation, and manual publication gate. No default catalog submission. Fresh installation and live upgrade testing required before stable release.

## v2.0.0 stable-release acceptance

- Verify Marketplace direct-link install and update from one version to another on supported HA; check resource registration, duplicate resource prevention and rollback.
- Create a fresh strategy dashboard with no YAML, test a home with no thermostat, and test discovery/permissions as administrator and non-admin. Confirm selection persistence, mobile/kiosk behavior, custom icons, weather assets and user/device isolation.
- Install, configure, unload, reload and update Companion on a real HA installation; check successful ESPN response, legacy relay and TeamTracker fallback, cache recovery and error handling. Validate HACS and hassfest checks; record test versions and logs.
- Review public Git history and source/asset rights; no household-specific configuration, tokens, camera images or other private content. Validate final screenshots with simulated data. Confirm branding and third-party service terms; MIT approved. Then publish formal releases; catalog submission explicitly deferred.

## Next major iteration after v2.0.0 stabilization — Information ticker

### Approved scope (December 9, 2026)

- Add a master Enable ticker switch on the main Settings view. When disabled, remove the entire ticker bar and reclaim its layout space; preserve all ticker preferences.
- Add a dedicated Ticker Settings view, linked from main Settings, accessible even when the ticker is off. Move detailed ticker controls from Settings and Entities into this view; retain existing settings and support legacy static dashboards.
- Allow custom ticker text, independent weather inclusion/exclusion, and optional sports scores. Reuse the existing weather fields, custom text, entity selections and sports team/data engine rather than duplicating requests.
- Allow weather-free, sports-only, custom-text-only and mixed tickers. Preserve per-user shared settings, device-specific overrides, exports/imports and existing configuration on upgrade. No source is required, and no new external downloads or data sources are enabled by default.

- Provide a live ticker preview on the dedicated Ticker Settings page, preferably sticky at the top with responsive behavior. Preview actual configured text, selected sources, ordering, theme, colors, separators, speed and display mode as settings change, without requiring navigation back to the dashboard. Preview remains available when the main ticker is disabled; respect reduced-motion and privacy settings, reuse existing cached data, and avoid extra polling or unintended preference writes.

- Offer three user-selectable ticker display modes: continuous scrolling (adjustable speed), stationary rotating messages (adjustable message interval), and stationary text (no automatic motion). Reflect the selected mode in the live preview, preserve mode preferences when disabled, and respect reduced-motion settings.

### Approved dashboard navigation enhancement

- Add a dedicated Enable home dashboard icon (dashboard shortcut) switch on the main Settings page, independent of destination and icon selection. Hide the shortcut across all themes and screen sizes when disabled; preserve the configured dashboard destination and icon so re-enabling restores them. Retain existing Disabled configurations during migration and support shared/device-specific preferences.

### Proposed enhancements for owner review (not yet approved implementation scope)

- Collapsible sections, reorderable source and message blocks, per-source enable switches, per-message scheduling and expiry.
- Source adapters for calendar events/countdowns, household climate, doors/locks/security, now playing, energy/solar, astronomy, battery/maintenance alerts and user-selected HA entities with friendly labels, units, precision, conditional visibility and custom text.
- Optional RSS/news headlines (review endpoint safety, attribution, privacy and terms); opt-in calendar/media/security content for shared displays.
- Reuse selected sports teams by default; optionally choose a separate ticker subset and filter live/final/upcoming games. Reuse cached data and respect freshness; no duplicate polling loops.
- Scroll direction, separators, typography, height, theme-aware colors, reduced-motion support, overflow and small-screen behavior.
- Priority messages (e.g., selected leak/door/weather alerts) with expiry, rate limits, acknowledgement where supported and a return to normal rotation; no replacement for safety alarms.
- Local-only sources and optional privacy profiles/device-level selections; hide unknown/unavailable values by default, distinguish stale data, and handle empty sources gracefully.
- Provide migration and regression tests for old ticker preferences, disabled layout across themes/screens, shared/device isolation, no-source behavior, privacy, and refresh efficiency.

Version number to be decided after v2.0.0 testing. Roadmap only; do not implement, publish or trigger validation for this documentation change.

## Future

- Modern Habitat: Concept B, Hemma and UI Lovelace Minimalist inspiration. Light/dark, efficient card surfaces and native controls; avoid Material Rounded, Home Style, Nordic, conventional iOS and Bubble theme as visual foundations. Provide concepts first.
- Separate Liquid Glass-inspired theme with translucent surfaces, legibility, reduced-motion/transparency and low-performance fallbacks; no proprietary artwork.
- Further data-driven LCARS graphics and Master Systems Display.
- Dedicated sports game detail, richer camera detail and optional motion/doorbell interruption; wider sports coverage when appropriate.
- Astronomy detail and more precise ephemeris if needed. Current weather includes estimated lunar illumination and solar times.
- Native Apple TV/tvOS and Siri Remote navigation; optional background music decision deferred.
- Other theme ideas: The Lord of the Rings, Studio Ghibli, OutKast ATLiens, Calvin and Hobbes, The Great Wave, Atlanta street-art inspiration, Firefly, NES Zelda/Mario/Mario 3, SportsCenter-style graphics; all subject to asset and branding review.
- Future Marketplace catalog submission only after explicit approval.
