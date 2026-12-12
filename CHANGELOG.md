# Changelog

## HomeStar 4000+ 2.4.2

**After updating, open HomeStar first on the browser you used with 2.4.1.** Keep its site data and allow settings to finish syncing before opening another display. Existing preferences and backups stay in place.

- HomeStar saves registry bindings with shared Home Assistant preferences or the browser's device-specific settings. If an entity is renamed, a different device taking its old ID cannot inherit an established selection.
- In **Settings → Dashboard configuration & profiles → Review saved references**, check **Inferred matches** if you replaced devices before tracking began. HomeStar leaves conflicting references inactive until you confirm the intended resource.

No Companion update is required.

## HomeStar 4000+ 2.4.1

**Update in place and reload HomeStar on each display.** Keep your existing profile, browser data and backups. You do not need to reset the dashboard or reselect your devices.

- Restores live readings and timer selections after the 2.4.0 upgrade when saved references match the current registry without conflicting evidence. Existing registry bindings take priority. HomeStar retries temporary registry failures.
- For remaining mismatches, open **Settings → Dashboard configuration & profiles → Review saved references**. Check any devices you replaced before the first successful registry match.
- Moves the monitoring explanation into **Timers & Alarms Settings → Timer Monitor** and hides the empty alert panel. Companion is unchanged.

## HomeStar 4000+ 2.4.0

**Back up Home Assistant and export your dashboard before updating.** Reload after installation. In Settings → Dashboard configuration & profiles → Review saved references, confirm the correct registry entries for each group. Legacy and imported selections without matching registry proof stay inactive until reviewed. Keep all recovery files private.

- Follow renamed entities, preserve display order and separate shared selections from browser overrides.
- Track individual countdowns and upcoming alarms across HomeStar views. Enable visual alerts in Timers & Alarms settings. Acknowledging an alert only clears it on this display.
- Open a timer to preview a targeted Alexa request when HomeStar can distinguish it. Check Alexa for the actual result. Turn on **Include reported paused timers** to see paused timers again.

Monitoring runs while HomeStar is active. Closing, suspending or disconnecting the dashboard may cause missed alerts. Alexa timers keep running independently. No Companion update or additional integration is required.

## HomeStar 4000+ 2.3.0 — Timers & Alarms

Regular numbered development update for existing custom Marketplace installations. Back up settings and update in place; no Companion update or dashboard recreation is required. On a legacy static dashboard use Settings → Dashboard configuration & profiles → Upgrade dashboard views to refresh the two renamed tab titles if needed.

- Reorder current ticker messages directly, with drag handles and arrow buttons. Priority announcements retain precedence.
- Select timer and alarm devices together, expand individual sensors, see full and partial selections, retain list scroll/filter/expanded state and receive adjacent save feedback.
- Display device-friendly timer names and next-alarm times. Open controls from a timer or alarm row.
- Start timers and alarms from the dedicated view and slideshow popups, including the slideshow display menu when no timer is active.
- Alexa alarms use a selected Echo and custom voice command, e.g. set an alarm for 6:00 AM. Dismiss display and stop on Echo are distinct; stopping timers may stop multiple timers on that Echo. Alexa alarm cancellation by reported time is best effort and requires confirmation.
- Existing whole-device selections include discovered alarm sensors; individual selections are retained. No backend change.

Development release, not a catalog submission or declaration of public readiness. HA/Echo service acceptance does not prove the spoken command succeeded. Next-alarm sensors only expose what the integration reports; real-device alarm/stop, iOS selection behavior, ticker touch drag and live upgrade verification remain pending.


## HomeStar 4000+ 2.2.1 — development testing prerelease

For existing testers: enable this repository's Pre-release switch in Marketplace, back up your dashboard settings, install the update in place, then reload the browser. No Companion update or dashboard recreation is needed.

- Optimize lighting group and room mapping editors to avoid repeated candidate scans and redundant rebuilds.
- Collapse main Settings sections except Display & playback; preserve profile copy/share/fresh choices.
- Group timer sensors by registered device, make device checkboxes visible, automatically match unambiguous Alexa speakers, and clarify timer expiration controls.
- Move ticker speed into live preview and weather ticker immediately below; clarify all versus selected slideshow pages.
- Improve mobile layout, prevent ticker preview overlap, replace Entities navigation with a compact dropdown, and repair Top and floating action controls.
- Preview and explicitly import preference backups with adjacent feedback. Reduce synchronization request bursts and pause shared writes on connection failure.

Testing release only. Companion remains at 2.1.0. Real-device performance, iOS scroll geometry, shared-settings recovery and Alexa actions require live acceptance testing. This is not a public-ready stable release or a Marketplace catalog submission.


## Version 2.2.0

- Upgrade existing static dashboards in place: add dedicated Ticker Settings, Timers, Timer Settings and Credits views while retaining existing cards and configuration.
- Create or reconfigure a HomeStar dashboard with an independent fresh profile, an independent copy of another dashboard, or shared settings with another dashboard. Copy uses the complete effective source configuration, including original dashboard-defined room mappings and entity choices.
- Complete dashboard JSON export and independent restore; legacy preference backups remain supported.
- Discover lighting-labeled and clearly named switch-controlled fixtures; retain explicit saved selections and exclusions. Review new suggestions before using room-wide controls.
- Dedicated timer controls, selected native/Alexa timer countdowns, configurable active-only/always/disabled slideshow page, duration presets, optional estimated expiration alerts and ticker integration.
- Dashboard and actual installed Companion version displayed at the top of Settings. Credits appear only in their dedicated view.
- Companion remains at 2.1.0. No backend change, dependency bump or restart required for this dashboard-only release.

Before upgrading, export your existing preferences and back up Home Assistant. On an existing static dashboard, open Settings → Dashboard configuration & profiles → Upgrade dashboard views, approve the backup and navigation change, then reload. On a new or existing community dashboard, choose Copy, Share or Fresh explicitly. Copy snapshots can contain personal configuration and are visible to users allowed to read the destination dashboard. Alexa commands are unverified on real devices; native timers require existing timer helpers. Local expiration alerts are estimates, not confirmation of ringing or cancellation.

## Version 2.1.0

- New dedicated Ticker Settings page, accessible from existing and community dashboards without recreating them.
- Master ticker switch; continuous scroll, rotating messages and stationary text; live preview with full ordered content and playback controls.
- Reorder and enable weather, selected entity values, multiple custom messages, sports, calendars, birthdays/countdowns, active timers, security, climate, media, energy, maintenance and existing HA news/RSS entities. Configure custom message schedules, conditions, expiry and priority. Choose page visibility, separator, direction, timing and appearance.
- Independently hide the dashboard shortcut without losing its destination or icon.
- Select switch-controlled lights explicitly, with label/name-based suggestions, inherited Home Assistant areas, and mixed light/switch fixture and room controls. Existing light groups, selections, exclusions and room overrides are preserved. Never automatically select appliances or power-control switches.

Before updating, back up Home Assistant and export HomeStar settings. After updating, open Settings → Ticker Settings and Entities → Switch-controlled lights. Review suggested switches before saving. Existing ticker behavior is preserved until new options are enabled. Native active timers and selected Alexa timestamp sensors are read-only ticker sources; separate Timers page, Alexa timer control, and expiration navigation are future features. News/RSS uses configured Home Assistant entities, not a built-in external feed reader.

## Version 2.0.0

- Install and update HomeStar through Marketplace; existing manual dashboards and saved preferences are retained.
- Create a new dashboard from the community dashboard selector, with graphical setup and entity discovery.
- Optional HomeStar Companion supplies cached ESPN data; TeamTracker and the legacy ESPN relay remain supported fallbacks.
- Optional WeatherStar assets can be installed with explicit private-use consent. No third-party asset files are included; manual instructions and built-in alternatives remain available.
- Includes a dedicated Credits view and MIT licensing for original software.

Before upgrading, back up your Home Assistant installation and export HomeStar preferences. No routine YAML changes are required for existing Marketplace installations. This numbered release is initially a prerelease while the in-place upgrade is verified.

## 1.9.0 — testing candidate

- Approved MIT source license (Dan Upshaw), project credits, third-party notices and explicit nonredistribution consent.

- Optional WeatherStar asset status and explicit personal-use installation via Companion, plus upstream WOFF support.
- Marketplace dashboard metadata and graphical seven-view dashboard strategy including Credits with discovery.
- Camera, media and calendar discovery requires explicit opt-in; existing selections and per-user/device settings retain their original storage namespace.
- Supports optional HomeStar Companion cached ESPN relay, legacy REST command, TeamTracker and direct ESPN.
- Generic weather discovery replaces the previous location-specific fallback; no thermostat required for new homes.
- Public-facing documentation, validation workflows and manual release gate. No default catalog request.

## 1.7.0 and earlier

- 1.7: LCARS native shortcut alignment and project badge.
- 1.6: Astronomy, sunrise/sunset, adaptive sports typography and sticky navigation.
- 1.5: Media power, sort dialogs, flexible sports rows, dashboard/icon selection and LCARS refinements.
- 1.4: Rich player controls, sports fallback, sorting, shortcut, optional weather assets, responsive LCARS.
- 1.3: Shared per-user configuration, device-specific overrides and migration.
- 1.2: Camera/media expansion, calendar and lighting editors, mobile fixes.
- 1.1: Themes, sports, weather and page settings.
- 1.0: Original stable manual dashboard.
