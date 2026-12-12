# The Home Channel / HomeStar 4000+

**Your home information channel.** Created by [Dan Upshaw](https://github.com/danupshaw), developed with OpenAI ChatGPT. [Credits](CREDITS.md).

<img src="icon.png" alt="The Home Channel" width="160">

**Your home information channel.** HomeStar turns Home Assistant into a full-screen, interactive information channel for a wall tablet, browser or kiosk. It includes a retro weather-broadcast theme and an LCARS-inspired theme, with no required backend, separate server or paid subscription.

## HomeStar 4000+ 2.4.0

**Back up Home Assistant and export your dashboard before updating.** Reload after installation. In Settings → Dashboard configuration & profiles → Review saved references, confirm the correct registry entries for each group. Legacy and imported selections without matching registry proof stay inactive until reviewed. Keep all recovery files private.

- Follow renamed entities, preserve display order and separate shared selections from browser overrides.
- Track individual countdowns and upcoming alarms across HomeStar views. Enable visual alerts in Timers & Alarms settings. Acknowledging an alert only clears it on this display.
- Open a timer to preview a targeted Alexa request when HomeStar can distinguish it. Check Alexa for the actual result. Turn on **Include reported paused timers** to see paused timers again.

Monitoring runs while HomeStar is active. Closing, suspending or disconnecting the dashboard may cause missed alerts. Alexa timers keep running independently. No Companion update or additional integration is required.

[Migration and recovery](docs/MIGRATION.md) · [Timer behavior](docs/TIMER-ARCHITECTURE.md)

[![Open in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=danupshaw&repository=HomeStar-4000&category=plugin)

> ⚠️ **Important:** This is an independently maintained community project provided without warranty or guaranteed support. Install and use it at your own risk. Please review the Disclaimer, Warranty, and Support section before proceeding.

## HomeStar 4000+ 2.3.1 — Alexa timer countdown recovery

Regular numbered development update. Back up preferences, update in place and reload the browser. Companion 2.1.0 is unchanged; no dashboard recreation or migration is required.

- Use the earliest future expiration reported in Alexa Media Player's active timer details when available, instead of a stale next-timer timestamp that can hide successfully created timers. Fall back to the ordinary timestamp for integrations without usable details.
- Keep the existing native timer and Alexa command paths, alarm creation/cancellation, selection and profile settings. Countdown, ticker and timer controls share the corrected timer lookup. Estimated expiration tracking recognizes a newer countdown on the same Echo without treating it as the previous timer.
- Clarify that starting an Echo timer sends a command and that sensor confirmation may take time; avoid duplicate requests.

Development release, not a public-readiness declaration or Marketplace catalog submission. The next future timer is shown per selected sensor; this is not a full queue editor. Alexa sensor reports and estimated expiration do not prove audible ringing or successful cancellation. Live acceptance and update-dialog verification remain pending.

## HomeStar 4000+ 2.3.0 — Timers & Alarms

Regular numbered development update for existing custom Marketplace installations. Back up settings and update in place; no Companion update or dashboard recreation is required. On a legacy static dashboard use Settings → Dashboard configuration & profiles → Upgrade dashboard views to refresh the two renamed tab titles if needed.

- Reorder current ticker messages directly, with drag handles and arrow buttons. Priority announcements retain precedence.
- Select timer and alarm devices together, expand individual sensors, see full and partial selections, retain list scroll/filter/expanded state and receive adjacent save feedback.
- Display device-friendly timer names and next-alarm times. Open controls from a timer or alarm row.
- Start timers and alarms from the dedicated view and slideshow popups, including the slideshow display menu when no timer is active.
- Alexa alarms use a selected Echo and custom voice command, e.g. set an alarm for 6:00 AM. Dismiss display and stop on Echo are distinct; stopping timers may stop multiple timers on that Echo. Alexa alarm cancellation by reported time is best effort and requires confirmation.
- Existing whole-device selections include discovered alarm sensors; individual selections are retained. No backend change.

Development release, not a catalog submission or declaration of public readiness. HA/Echo service acceptance does not prove the spoken command succeeded. Next-alarm sensors only expose what the integration reports; real-device alarm/stop, iOS selection behavior, ticker touch drag and live upgrade verification remain pending.

## HomeStar 4000+ 2.2.1 — development testing update

For existing testers: back up your dashboard settings, install the update in place, then reload the browser. No Companion update or dashboard recreation is needed.

- Optimize lighting group and room mapping editors to avoid repeated candidate scans and redundant rebuilds.
- Collapse main Settings sections except Display & playback; preserve profile copy/share/fresh choices.
- Group timer sensors by registered device, make device checkboxes visible, automatically match unambiguous Alexa speakers, and clarify timer expiration controls.
- Move ticker speed into live preview and weather ticker immediately below; clarify all versus selected slideshow pages.
- Improve mobile layout, prevent ticker preview overlap, replace Entities navigation with a compact dropdown, and repair Top and floating action controls.
- Preview and explicitly import preference backups with adjacent feedback. Reduce synchronization request bursts and pause shared writes on connection failure.

Testing release only. Companion remains at 2.1.0. Real-device performance, iOS scroll geometry, shared-settings recovery and Alexa actions require live acceptance testing. Distributed as a regular numbered release for convenient custom-repository updates. This is not a declaration of public readiness or a Marketplace catalog submission.

## Version 2.2.0

- Upgrade existing static dashboards in place: add dedicated Ticker Settings, Timers, Timer Settings and Credits views while retaining existing cards and configuration.
- Create or reconfigure a HomeStar dashboard with an independent fresh profile, an independent copy of another dashboard, or shared settings with another dashboard. Copy uses the complete effective source configuration, including original dashboard-defined room mappings and entity choices.
- Complete dashboard JSON export and independent restore; legacy preference backups remain supported.
- Discover lighting-labeled and clearly named switch-controlled fixtures; retain explicit saved selections and exclusions. Review new suggestions before using room-wide controls.
- Dedicated timer controls, selected native/Alexa timer countdowns, configurable active-only/always/disabled slideshow page, duration presets, optional estimated expiration alerts and ticker integration.
- Dashboard and actual installed Companion version displayed at the top of Settings. Credits appear only in their dedicated view.
- Companion remains at 2.1.0. No backend change, dependency bump or restart required for this dashboard-only release.

Before upgrading, export your existing preferences and back up Home Assistant. On an existing static dashboard, open Settings → Dashboard configuration & profiles → Upgrade dashboard views, approve the backup and navigation change, then reload. On a new or existing community dashboard, choose Copy, Share or Fresh explicitly. Copy snapshots can contain personal configuration and are visible to users allowed to read the destination dashboard. Alexa commands are unverified on real devices; native timers require existing timer helpers. Local expiration alerts are estimates, not confirmation of ringing or cancellation.

[Migration and profile guide](docs/MIGRATION.md).

## Version 2.1.0

[Read the Ticker Settings and switch-controlled lighting guide](docs/TICKER.md).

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

## Preview

| WeatherStar Classic | LCARS-inspired |
| --- | --- |
| ![WeatherStar weather screen](screenshots/weatherstar.jpg) | ![LCARS weather screen](screenshots/lcars.jpg) |

*Simulated data; optional original WeatherStar assets are not bundled.*

## Features

| Screen | Features |
|---|---|
| Indoor Conditions | Thermostats, room temperatures and humidity, configurable sensor averages |
| Lights On | Room and fixture grouping, individual and group controls |
| Fans | Animated status, speed and controls |
| Doors & Locks | Open/unlocked/unavailable status |
| Calendar | Combined calendars, 1–5 days |
| Now Playing | Up to 18 players per set, detail popup, transport, volume, supported grouping and Music Assistant browsing |
| Cameras | Snapshot grid, overflow sets, native live view when supported |
| Sports Scores | Team logos, last/next/live games, ESPN links, configurable 1–10 teams per set |
| Current Weather | Animated conditions, solar times, moon phase and estimated illumination |

Customize page order, slideshow timing, theme, ticker, navigation shortcut and entity selections through the seven dashboard views. An optional Active Player screen is disabled by default. Preferences are saved per HA user with opt-in device-specific overrides. All controls depend on the capabilities and permissions exposed by Home Assistant.

## Install from a repository link (HA 2026.11 or later)

1. Use the Marketplace link above, or **Settings → Marketplace → Add from link**, paste `https://github.com/danupshaw/HomeStar-4000` and choose **Dashboard** if prompted. Before a stable GitHub release is published, Marketplace may offer the default-branch commit as a preview. Only test this in a backed-up installation.
2. Install the package and reload the browser. Marketplace registers the JavaScript module for storage-managed resources. If you manage resources in YAML, follow Marketplace's instructions instead.
3. Open **Settings → Dashboards → Add dashboard → Community dashboards → HomeStar 4000+**. Choose a dashboard name, enable or disable discovery, and optionally include cameras, media and calendars. Sensitive-content discovery is off by default. No dashboard YAML is required for this strategy.
4. Open the dashboard. Use Settings, Entities, Sports, Lighting Groups and Room Mapping to customize it. No thermostat or sensors are required to create a dashboard; empty states are supported. Automatic discovery groups temperature/humidity sensors using visible HA area/device registry data when available; review the discovered sensors for suitability. Choose cameras/calendars intentionally. HomeStar does not modify HA device registry or native group membership.
5. Optional: install [HomeStar Companion](https://github.com/danupshaw/HomeStar-4000-Companion) for the server-side sports relay and shared cache. HomeStar remains usable without it.

If the Community dashboard tile is missing after reload, verify the resource exists and the browser console has no module errors. As a fallback, create a dashboard using the Raw configuration editor and paste `strategy: {type: "custom:homestar-4000"}` or the [generic static dashboard example](dashboard.example.yaml). Existing static dashboards remain supported.

## Upgrading an existing manual HomeStar installation

**Keep the original dashboard; do not create a replacement unless you want one.** Export HomeStar settings on every device with local overrides, back up the dashboard's raw YAML and the installed JavaScript file, and record the existing resource URL. The storage keys and card types have not changed. A strategy-generated dashboard uses the same per-account preferences; it is not a separate profile.

Remove the old `/local/homestar-4000.js?...` resource (not the backup file) before installing the Marketplace package. Do not load both copies: custom-element registration is browser-wide and the older module can win. Install through Marketplace, reload, and verify all six original views and Credits (in Settings or the new strategy) and settings. Do not clear site data or restore defaults during migration. Previously saved server settings and device preferences are retained. Users upgrading from v1.2 and earlier should import previous browser settings explicitly from Settings → Settings synchronization, before clearing browser data. Do not overwrite existing shared categories with legacy settings.

Rollback: remove the Marketplace resource/package, restore the manual resource and previous JS with a new cache-busting suffix, restore dashboard YAML only if changed, then reload. A backup/export is especially important for per-device overrides. Do not delete or edit HA internal storage files. Once published releases exist, Marketplace can install another available version; older release branches are not formal releases.

## Optional Companion and sports data

The dashboard prefers `homestar_companion.espn_request`, then an existing `rest_command.homestar_espn`, then TeamTracker sensors when the relay fails or is missing usable data, then direct ESPN. It preserves valid history and identifies stale data. The legacy [relay example](sports-relay.example.yaml) remains supported; no YAML relay is required if Companion is installed. The companion is separately installed and enabled through Settings → Devices & services → Add integration. Existing manual relays can remain in place during migration. ESPN endpoints are unofficial, can change, and have no service guarantee. TeamTracker also relies on ESPN; it is a fallback access method, not an independent data provider. Sports data, supported logos and game links are returned by ESPN. No sports team is preselected.

## Appearance and optional local graphics

HomeStar includes built-in CSS/SVG and system-font fallbacks. The original WeatherStar fonts and GIFs are not included. For private personal use only, with explicit agreement not to redistribute or incorporate assets into any publicly released project, an administrator can opt in to direct upstream downloads in Settings → Optional WeatherStar assets using the configured Companion. No assets are downloaded by default. Existing local copies are preserved. See [optional asset instructions and terms](docs/WEATHER-ASSETS.md). Do not redistribute restricted assets. The LCARS-inspired presentation is independently authored; no original Star Trek artwork or sounds are bundled. Modern Habitat and Liquid Glass-inspired themes are future work.

## Privacy and security

HomeStar uses the authenticated HA frontend; no long-lived token, public HA endpoint or external server is required. Entity state, room mapping, calendar details and camera streams are processed by HA/browser; external sports requests send team/league/schedule identifiers and weather location lookups send the selected location/coordinates to Open-Meteo. Artwork and team logos may be loaded from their provider URLs. These requests expose normal network metadata to those providers. No analytics or telemetry are implemented by HomeStar. Shared settings use HA per-user frontend storage; device overrides live in browser storage. Clearing site data removes local overrides. Native HA permissions apply to device actions. Config exports may contain personal entity names and should not be posted publicly.

## Support and development

- [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Release verification](TEST-REPORT.md) · [Security policy](SECURITY.md)
- [Report a bug](https://github.com/danupshaw/HomeStar-4000/issues/new/choose). Provide HA/version/browser and a redacted error; never attach credentials or private camera/calendar data.
- `node --check homestar-4000.js`; run `python tests/v200.py` and the other browser test suites (Playwright + PyYAML + Chromium).
- Minimum intended Marketplace version: HA 2026.11.0; actual supported versions depend on the live release test matrix. Manual installation remains possible using the JS and the generic example, but earlier HA versions are not supported by the v2 Marketplace release.

## Marketplace update notes

For a Marketplace update, open **Settings → Updates** in Home Assistant and select the pending update. The release summary gives the new version, what changed, and any steps you need to take. Each future Marketplace release will include the same versioned summary in this README.

## ⚠️ Disclaimer, Warranty, and Support

This project is independently developed and maintained on a voluntary basis. It is made available to the community in the hope that others will find it useful.

### No Warranty

This software is provided **"as is" and "as available," without warranty of any kind, either express or implied.** No guarantees are made regarding its functionality, reliability, stability, security, compatibility, performance, or continued development.

Installation and use of this software are entirely at your own risk.

### User Responsibility

By choosing to install or use this software, you assume responsibility for maintaining, troubleshooting, and recovering your own Home Assistant installation.

Users are strongly encouraged to maintain current backups before installing, updating, or modifying this software.

To the fullest extent permitted by applicable law, the developer assumes no responsibility or liability for data loss, system instability, configuration changes, service interruptions, incompatibilities, or other damages resulting from the installation, use, update, or removal of this software.

### Support and Bug Reporting

Bug reports, feature requests, constructive feedback, and community contributions are welcomed and encouraged. Please submit these through the repository's GitHub Issues section.

While I genuinely want to help users resolve problems and improve the software, my availability to provide support is limited by my professional and personal commitments.

Support is provided on a voluntary, best-effort basis. No guarantee is made regarding:

- Responses to reported issues or support requests.
- Timelines for investigating or resolving problems.
- Availability of bug fixes or software updates.
- Compatibility with future Home Assistant releases.
- Continued maintenance or development.
- The ability to repair or restore affected Home Assistant installations.

Users should be prepared to independently troubleshoot and resolve problems that may arise.

I appreciate your understanding, patience, and willingness to contribute to making this project better for everyone.

— Dan Upshaw

Original software is licensed under [MIT](LICENSE), copyright © 2026 Dan Upshaw. See [Credits](CREDITS.md) and [third-party notices](THIRD-PARTY-NOTICES.md). Third-party asset rights remain subject to their original terms; the optional installer is not express third-party clearance.
