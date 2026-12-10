# Changelog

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
