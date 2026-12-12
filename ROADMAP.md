# HomeStar roadmap

## 2.4.0

Registry-backed preferences, per-group review and recovery, individual timer projection, foreground scheduling, alert reconciliation and guarded speaker requests. See [identity](docs/IDENTITY-ARCHITECTURE.md) and [monitoring](docs/TIMER-ARCHITECTURE.md).

## Next acceptance work

- Verify Marketplace update notes, in-place installation, profile recovery and registry permissions on real HA installations.
- Check iOS suspension, device renames, delayed Alexa events and English command interpretation on hardware. Preserve evidence of unsupported variants.
- Evaluate an optional Timer Tiger adapter after that independent project defines its capabilities. Keep built-in monitoring available.
- Reserve 3.0.0 for a later milestone after live verification. Keep Companion optional.

## Historical milestones

## v1.9.0 testing candidate — direct-link distribution

- Marketplace dashboard package with a registered community dashboard strategy, automatic discovery and graphical setup, six existing views plus Credits and manual-install migration.
- Optional separate [HomeStar Companion](https://github.com/danupshaw/HomeStar-4000-Companion) integration: restricted ESPN relay, bounded shared cache, GUI setup, compatible with previous manually configured relays. Existing TeamTracker and direct ESPN fallbacks remain.
- Optional authentic asset installer: direct pinned upstream downloads via Companion with administrator consent, local status, no overwrite, and built-in fallbacks. Live missing-file acquisition remains unverified; retain optional downloader under owner-approved private-use interpretation, with manual fallback and explicit rights limitations.
- Versioned release workflow, validation workflows, privacy review, public documentation, and manual publication gate. No default catalog submission. Fresh installation and live upgrade testing required before stable release.

## v2.0.0 stable-release acceptance

- Verify Marketplace direct-link install and update from one version to another on supported HA; check resource registration, duplicate resource prevention and rollback.
- Create a fresh strategy dashboard with no YAML, test a home with no thermostat, and test discovery/permissions as administrator; live non-admin testing deferred by owner to a future release. Confirm selection persistence, mobile/kiosk behavior, custom icons, weather assets and user/device isolation.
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

- Approved active Echo timer controls: pause, resume, stop/cancel and restart the selected timer where supported, through the same targeted custom Alexa command adapter as creation. Display controls appropriate to current state and verified capabilities. Preserve the original duration/name when known; if missing, ask for a new duration instead of guessing. Use uniquely identified timers or explicit device-level stop controls when the provider cannot address individual simultaneous timers.
- Example tested command pattern for a physical timer button: single press sends "stop timers", double press sends "set a timer for four minutes", hold sends "set a timer for seven minutes", using targeted media_player.play_media with media_content_type="custom". Reuse the generic command pattern; do not require a pre-existing automation. Validate pause/resume and named timer targeting separately; broad "stop timers" must be clearly labeled and must not inadvertently stop unrelated timers.
- Add configurable Timer Alert Mode: on confirmed or locally inferred expiration of a previously active timer, temporarily interrupt slideshow playback, jump to Timers, prominently display the expired timer and source, and pulse/change ticker color with adjustable alert behavior and reduced-motion/static alternative. Independently configure ticker alert, auto-navigation, alert duration and per-device opt-in. Respect master ticker off unless explicitly opted into alert-only visibility. Keep expired timers in an acknowledgment queue even when conditional Timers page would otherwise disappear. Handle simultaneous expirations, avoid duplicate alerts and distinguish cancellation, unavailable data and predicted expiration from confirmed ringing.
- Present large accessible Acknowledge & end alarm and Restart timer buttons on expiration screen. Send targeted Alexa stop/alarm command for Echo timers and native HA actions where applicable; restart using the original known duration after stopping the expired alert, avoid duplicate or ambiguous commands. Separate local acknowledgment from confirmed remote alarm cessation; show unconfirmed/error status and permit intentional retry. Once all alerts are acknowledged, restore previous slideshow page/playback state and normal ticker; retain active timers and persistent page preferences. Test real Echo expiration/stop/pause/resume/restart, multiple timers, disconnect/reconnect, duplicate event prevention, canceled vs expired timers, alert interruption and restoration, accessibility and permissions. No assumption that next-timer sensor alone confirms ringing or alarm dismissal.


- Approved Alexa/Echo timer creation approach: adapt Foxy FM's custom voice-command pattern. Verified reference implementation in danupshaw/Foxy-FM, custom_components/foxy_fm/__init__.py, voice() calls media_player.play_media with media_content_type="custom" and media_content_id containing the command, targeted to a discovered Alexa Media Player entity. This differs from ordinary audible TTS. Provide target individual Echo selection (exclude speaker groups unless supported), optional timer name, hours/minutes/seconds and quick presets, validated positive bounded duration, editable device voice-name aliases and command preview. Generate a natural-language timer command such as "Set a timer for 10 minutes on Kitchen Echo"; test both direct-device and explicit destination variants for reliable routing. Use a parameterized HA action/script or integration adapter rather than generating a separate automation for every timer or Echo; offer an optional user-configured script adapter where necessary. Do not require Foxy FM installation. Respect HA permissions and selected target allowlists; prevent duplicate submissions and avoid blindly retrying an ambiguous command. Confirm creation using the appropriate timer sensor update; distinguish request sent, confirmed, and not confirmed. Test named/unnamed timers, multiple timers, offline Echo, incorrect aliases, cancellation/expiration, and supported command grammar. Alexa create/control functionality remains subject to live verification; fall back to read-only Echo timers and native HA timer controls if unavailable.

- Add a Timers slideshow page and timer settings controls in the next major iteration after v2.0.0 stabilization. Offer three visibility modes: show only when an eligible timer is active (default), always show even when empty, or disabled. Keep ticker timer inclusion independent. Honor slideshow order, shared/device-specific preferences and theme/layout choices; dynamically insert/remove the page without interrupting playback unnecessarily or losing user preferences.
- Show all eligible active timers with readable countdowns, friendly names, originating device/source and soonest-expiry ordering. Calculate remaining time locally from available timestamps; handle simultaneous timers, expiration, cancellation, paused/unavailable state and empty content. Reuse the ticker's timer discovery, normalization and data engine.
- Provide an accessible timer creation interface directly on the page, including when no timer is active in persistent mode. Support selecting an eligible Home Assistant timer helper and setting a duration; start, pause, resume, cancel or restart only where supported by the entity/integration and permitted for the current HA user. Avoid automatically creating helpers or assuming arbitrary remote timers can be controlled.
- Support Amazon Echo/Alexa timer sensors as available. Example Echo installations expose Next timer sensors alongside Next alarm and Next reminder sensors. This establishes sensor availability in some configurations, not the populated data format, simultaneous timer attributes or write capabilities. During development verify active timestamps/attributes, deduplicate overlapping integration entities, handle stale/unavailable sources, and evaluate supported Alexa timer creation/control separately. Do not advertise Alexa write controls until verified; read-only timers remain supported where available.
- Preserve access to timer creation via the persistent page even when all timers expire. Consider a manual Timers entry point outside automatic rotation for conditional mode. Test dynamic page visibility, empty state, timer lifecycle, supported controls, permissions, countdown accuracy, no extra polling, mobile/kiosk layout and ticker integration.

### Approved independent dashboard profiles

- Offer a choice between existing shared HomeStar preferences and an independent named profile for each dashboard, including dashboards created with the community strategy and legacy static YAML dashboards. Allow multiple dashboards to explicitly share a named profile; allow a new independent profile to start from defaults or clone an existing one.
- Preserve current shared behavior and existing settings on upgrade; never silently split or overwrite preferences. Keep per-user privacy and device-specific overrides scoped to the chosen profile. Profile identity must survive dashboard renames and refreshes. Scope theme, page selection/order, entities, lighting/room mapping, sports, ticker, timers, shortcut and future settings consistently across every view. Support profile-aware export/restore, explicit deletion confirmation, migration and regression tests for cross-profile isolation and multi-device synchronization.
- Reuse the installed dashboard module, Companion and eligible data caches across profiles rather than requiring duplicate integrations or network polling. This is a post-v2.0 enhancement, not a stable-release blocker.

Version number to be decided after v2.0.0 testing. Roadmap only; do not implement, publish or trigger validation for this documentation change.

## Future

- Live non-administrator compatibility and permission testing (deferred from v2.0.0 at owner request; existing permission enforcement retained).

- Modern Habitat: Concept B, Hemma and UI Lovelace Minimalist inspiration. Light/dark, efficient card surfaces and native controls; avoid Material Rounded, Home Style, Nordic, conventional iOS and Bubble theme as visual foundations. Provide concepts first.
- Separate Liquid Glass-inspired theme with translucent surfaces, legibility, reduced-motion/transparency and low-performance fallbacks; no proprietary artwork.
- Further data-driven LCARS graphics and Master Systems Display.
- Dedicated sports game detail, richer camera detail and optional motion/doorbell interruption; wider sports coverage when appropriate.
- Astronomy detail and more precise ephemeris if needed. Current weather includes estimated lunar illumination and solar times.
- Native Apple TV/tvOS and Siri Remote navigation; optional background music decision deferred.
- Other theme ideas: The Lord of the Rings, Studio Ghibli, OutKast ATLiens, Calvin and Hobbes, The Great Wave, Atlanta street-art inspiration, Firefly, NES Zelda/Mario/Mario 3, SportsCenter-style graphics; all subject to asset and branding review.
- Future Marketplace catalog submission only after explicit approval.

## v2.1.0 implementation status

Dedicated ticker editor (including existing static dashboards), master switch, three modes, source toggles/order, custom messages with schedules/conditions/expiry/priority, full-content preview and playback, appearance/page selection, independent shortcut toggle, active timer display, and explicitly selected switch-controlled lights implemented. Browser validation and live acceptance remain required. Dedicated Timers page, Alexa write controls, alarm expiration navigation, independent dashboard profiles, and additional themes remain roadmap items. News/RSS uses existing HA entities; no external RSS downloader. Source-specific message scheduling beyond custom announcements can be refined later.

## v2.2.0 implementation

Static navigation upgrade, complete effective configuration backup/copy, explicit fresh/copy/share profiles, separate Ticker Settings and timer views, installed version labels, and safer automatic lighting discovery. Timer controls use native HA helpers and explicitly mapped Alexa speakers; Alexa pause/resume and confirmed ringing detection remain future work. Local estimated expiration alerts are opt-in. Live migration acceptance remains required. Independent versioning: do not bump Companion for dashboard-only changes.

## 2.2.1 development — post-upgrade mobile feedback

- Preserve working dashboard copy/share/fresh profiles. Collapse all main Settings sections except Display & playback, including profile management and synchronization.
- Reduce lighting-editor repeated candidate scans, repeated room options and unrelated rebuilds; verify performance on a populated mobile installation.
- Mobile: ticker preview stays in normal document flow, controls reflow within narrow screens, speed is in the preview and weather controls immediately below. Explicit all/selected ticker coverage with legacy behavior retained.
- Single sticky Entities selector, scroll to actual scroll container top, responsive bottom controls and combined floating Save/Top without duplicate overlays.
- Group timer sensors by registered HA device; automatically match an unambiguous Alexa media player on the same device; preserve legacy selections and offer countdown-only/manual mapping. Clarify expiration text. A next-timer sensor may expose only the next timer, not the complete queue.
- Stage JSON backup file, show filename/categories, explicit Import backup button and adjacent result; pause shared writes on synchronization failure and read in smaller batches.
- Dashboard-only candidate; Companion 2.1.0 unchanged. No release or remote CI initiated yet. Syntax and pure grouping/coverage checks passed; browser regressions and populated in-place acceptance pending.

## HomeStar 4000+ 2.3.0 — Timers & Alarms

Regular numbered development update for existing custom Marketplace installations. Back up settings and update in place; no Companion update or dashboard recreation is required. On a legacy static dashboard use Settings → Dashboard configuration & profiles → Upgrade dashboard views to refresh the two renamed tab titles if needed.

- Reorder current ticker messages directly, with drag handles and arrow buttons. Priority announcements retain precedence.
- Select timer and alarm devices together, expand individual sensors, see full and partial selections, retain list scroll/filter/expanded state and receive adjacent save feedback.
- Display device-friendly timer names and next-alarm times. Open controls from a timer or alarm row.
- Start timers and alarms from the dedicated view and slideshow popups, including the slideshow display menu when no timer is active.
- Alexa alarms use a selected Echo and custom voice command, e.g. set an alarm for 6:00 AM. Dismiss display and stop on Echo are distinct; stopping timers may stop multiple timers on that Echo. Alexa alarm cancellation by reported time is best effort and requires confirmation.
- Existing whole-device selections include discovered alarm sensors; individual selections are retained. No backend change.

Development release, not a catalog submission or declaration of public readiness. HA/Echo service acceptance does not prove the spoken command succeeded. Next-alarm sensors only expose what the integration reports; real-device alarm/stop, iOS selection behavior, ticker touch drag and live upgrade verification remain pending.
