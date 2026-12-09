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

### Approved expanded ticker features

- Provide two complementary real-time previews: an authentic animated/display-mode preview using the actual ticker renderer, and a full-content overview showing every currently eligible message at once, in its configured order, without waiting for scrolling or rotation. Update both immediately when preferences or underlying available data change; keep both accessible even when the main ticker is disabled. Wrap long text and offer manual pause/replay/previous/next controls for the animated preview.
- The full-content overview must show the final formatted text, separators, source labels and priority/order, with an indication of any active priority interruption. Optionally expand a separate list of scheduled, conditional, unavailable or privacy-filtered items with reasons (without exposing restricted content); distinguish these from messages actually eligible to appear now.
- Support multiple custom messages, optional schedules by day and time and expiration dates, and per-source/conditional display rules. Include forecast and precipitation chance among selectable weather fields; support birthdays and countdowns to user-selected events.
- Add independent typography size, ticker height, theme-controlled/custom colors, scroll direction and selection of slideshow screens on which the ticker appears. Preserve classic scrolling as the default for existing WeatherStar installations unless the user has selected otherwise.
- Make the complete ticker feature set configurable through the dedicated settings view; use collapsible sections and shared rendering/content logic rather than duplicate preview behavior. Test immediate full-content preview, source updates, ordering, schedule/condition changes, empty content, priority interruptions, privacy and all display modes.

### Approved source, layout and behavior enhancements

- Add an optional Active timers ticker source for Home Assistant timer entities and supported Amazon Echo/Alexa timers exposed through installed integrations (capability detection; do not assume every Echo or Alexa integration exposes timer state). Discover eligible sources and allow user selection, friendly labels and device-specific preferences. Display only active countdowns by default; omit idle, cancelled, finished, unknown and unavailable timers, and hide the entire source when no eligible timer is active. Calculate remaining time from available end timestamps locally, refresh the display and full-content preview in real time without aggressive polling, and handle multiple timers ordered by soonest expiry. Paused timers may be offered as a separate opt-in display option, clearly labeled. Preserve privacy settings and do not add external credentials or require Alexa for native timers. Test activation, expiration, cancellation, pause/resume, simultaneous timers, unavailable sources and no-active-timer behavior.

- Collapsible sections, reorderable source and message blocks, per-source enable switches, per-message scheduling and expiry.
- Source adapters for calendar events/countdowns, household climate, doors/locks/security, now playing, energy/solar, astronomy, battery/maintenance alerts and user-selected HA entities with friendly labels, units, precision, conditional visibility and custom text.
- Optional RSS/news headlines (review endpoint safety, attribution, privacy and terms); opt-in calendar/media/security content for shared displays.
- Reuse selected sports teams by default; optionally choose a separate ticker subset and filter live/final/upcoming games. Reuse cached data and respect freshness; no duplicate polling loops.
- Scroll direction, separators, typography, height, theme-aware colors, reduced-motion support, overflow and small-screen behavior.
- Priority messages (e.g., selected leak/door/weather alerts) with expiry, rate limits, acknowledgement where supported and a return to normal rotation; no replacement for safety alarms.
- Local-only sources and optional privacy profiles/device-level selections; hide unknown/unavailable values by default, distinguish stale data, and handle empty sources gracefully.
- Provide migration and regression tests for old ticker preferences, disabled layout across themes/screens, shared/device isolation, no-source behavior, privacy, and refresh efficiency.

### Approved dedicated Timers page

- Approved Alexa/Echo timer creation approach: adapt Foxy FM's custom voice-command pattern. Verified reference implementation in danupshaw/Foxy-FM, custom_components/foxy_fm/__init__.py, voice() calls media_player.play_media with media_content_type="custom" and media_content_id containing the command, targeted to a discovered Alexa Media Player entity. This differs from ordinary audible TTS. Provide target individual Echo selection (exclude speaker groups unless supported), optional timer name, hours/minutes/seconds and quick presets, validated positive bounded duration, editable device voice-name aliases and command preview. Generate a natural-language timer command such as "Set a timer for 10 minutes on Kitchen Echo"; test both direct-device and explicit destination variants for reliable routing. Use a parameterized HA action/script or integration adapter rather than generating a separate automation for every timer or Echo; offer an optional user-configured script adapter where necessary. Do not require Foxy FM installation. Respect HA permissions and selected target allowlists; prevent duplicate submissions and avoid blindly retrying an ambiguous command. Confirm creation using the appropriate timer sensor update; distinguish request sent, confirmed, and not confirmed. Test named/unnamed timers, multiple timers, offline Echo, incorrect aliases, cancellation/expiration, and supported command grammar. Alexa create/control functionality remains subject to live verification; fall back to read-only Echo timers and native HA timer controls if unavailable.

- Add a Timers slideshow page and timer settings controls in the next major iteration after v2.0.0 stabilization. Offer three visibility modes: show only when an eligible timer is active (default), always show even when empty, or disabled. Keep ticker timer inclusion independent. Honor slideshow order, shared/device-specific preferences and theme/layout choices; dynamically insert/remove the page without interrupting playback unnecessarily or losing user preferences.
- Show all eligible active timers with readable countdowns, friendly names, originating device/source and soonest-expiry ordering. Calculate remaining time locally from available timestamps; handle simultaneous timers, expiration, cancellation, paused/unavailable state and empty content. Reuse the ticker's timer discovery, normalization and data engine.
- Provide an accessible timer creation interface directly on the page, including when no timer is active in persistent mode. Support selecting an eligible Home Assistant timer helper and setting a duration; start, pause, resume, cancel or restart only where supported by the entity/integration and permitted for the current HA user. Avoid automatically creating helpers or assuming arbitrary remote timers can be controlled.
- Support Amazon Echo/Alexa timer sensors as available. Owner supplied a Bathroom Echo device screenshot showing two Next timer sensors (Unknown and Unavailable at capture), plus Next alarm and Next reminder sensors. This confirms timer sensor exposure in the owner's installation, not the populated data format, simultaneous timer attributes or write capabilities. During development verify active timestamps/attributes, deduplicate overlapping integration entities, handle stale/unavailable sources, and evaluate supported Alexa timer creation/control separately. Do not advertise Alexa write controls until verified; read-only timers remain supported where available.
- Preserve access to timer creation via the persistent page even when all timers expire. Consider a manual Timers entry point outside automatic rotation for conditional mode. Test dynamic page visibility, empty state, timer lifecycle, supported controls, permissions, countdown accuracy, no extra polling, mobile/kiosk layout and ticker integration.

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
