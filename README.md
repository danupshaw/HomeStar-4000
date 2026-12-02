# The Home Channel / HomeStar 4000+

A full-screen, rotating, interactive Home Assistant Lovelace dashboard inspired by classic local weather broadcasts. Runs entirely as a frontend custom card; no Docker, companion server, public HA exposure or long-lived HA access token required. The v1.1.0 release adds an initial LCARS-inspired theme, media, cameras, sports, weather and configurable page ordering.

## Screens

| Screen | What it does |
|---|---|
| Indoor Conditions | One or two thermostats, room temperature/humidity, configurable averaging and unavailable/dead-battery fallback |
| Lights On | Live room-organized lights, fixture grouping, individual and group controls, room toggles and optional whole-house light group |
| Fans | On/off, percentage speed, animated fan icon, power toggle and native More Info controls |
| Doors & Locks | Open doors, unlocked locks and unavailable security sensors; status only, not a security assurance |
| 3 Day Calendar | Today plus two days, all-day and timed events, native HA calendar API |
| Now Playing | Selected media players, title/artist/album, artwork when supplied, play/pause and volume when supported |
| Cameras | Periodic camera still images, selectable native More Info live stream where supported |
| Sports Scores | Selected teams, last completed game/date/opponent/score, next scheduled game and opponent; live score if present |
| Current Weather | Location, animated weather icon, temperature, wind, humidity, feels-like, dew point, ceiling, visibility, pressure where supplied |

## Install in Home Assistant

1. Copy `homestar-4000.js` into `/config/www/` using the File editor or Studio Code Server app. For a first install, create the `www` folder if needed and restart HA once if `/local/` is not yet served.
2. Go to Settings > Dashboards > Resources. Register `/local/homestar-4000.js?v=1.1.0` as a JavaScript module. On upgrades, edit the existing resource URL instead of registering a duplicate. Clear leading/trailing whitespace.
3. Create a storage-mode dashboard from scratch, open its Raw configuration editor, and paste the included `dashboard.example.yaml`. The example uses illustrative entity IDs; replace these or choose actual entities in Entities. The configuration must contain `climate` and `rooms` (an empty array is permitted). Use the same base configuration for the main card and Entities card.
4. Save and refresh the frontend. The new Sports settings view is needed for team selection. `swipe_nav: {enable: false}` disables the hass-swipe-navigation extension on this dashboard only, if installed; HomeStar handles screen gestures itself.
5. Optional: obtain the Star4000 fonts yourself from [TWC Classics](https://twcclassics.com/downloads.html), subject to their usage terms, and put them in `/config/www/homestar-fonts/` under the original filenames (`Star4000.ttf`, `Star4000 Large.ttf`, `Star4000 Large Compressed.ttf`, `Star4000 Extended.ttf`). No font files are bundled; monospace fallbacks work. No need to change existing font files.

## Upgrade from v1.0.0

Back up the current JS and dashboard raw YAML. Replace the JS and change the existing resource URL to `/local/homestar-4000.js?v=1.1.0`. Merge the new YAML or merge `dashboard.example.yaml` as a structural reference (camera/media defaults, optional weather sensors, Sports tab and the dashboard-level swipe setting). Existing localStorage preferences use the same key; old preferences are migrated by defaulting new fields. If you edited your YAML manually after the last supplied version, merge the new keys instead of overwriting your changes. New screens are enabled initially and can be disabled. Select desired cameras/media in Entities; choose sports teams in Sports. The LCARS theme is opt-in. If upgrade fails, restore the previous JS/YAML and set the resource URL back to `?v=1.0.0` (or a new rollback cache-busting value). Do not clear site storage if you wish to retain settings. No changes to devices or automations are made by installation.

## Use

- On a keyboard: Left/Right moves screens, Up/Down or tap title opens page list, Space pauses/resumes, Escape dismisses menu. Tablet: horizontal swipe inside the broadcast, tap title for page list, tap footer play/pause, tap entity for native controls. Slideshow pauses when opening native entity dialogs. If your tablet has an additional system-level gesture extension, verify on-device.
- Settings: logo text, scanlines (classic theme), 12/24-hour clock, screen duration, fade, ticker speed/fields/custom text, weather location, theme, and enabled/ordered pages. Drag by handles or use arrow buttons. At least one screen is kept enabled. Saved per browser; these are not server-wide preferences.
- Entities: select thermostats, room sensor sets (optional battery), lights, fans, contacts/locks, calendar, media players, cameras and additional ticker entities. Save changes. Use Restore entity defaults to discard custom selections after saving. Native light groups collapse only when every selected member is on. Virtual groups target explicitly configured members. Camera and media choices are not sent to external weather/sports endpoints.
- Sports: select league, search for team, add/remove teams. Manual numeric ESPN team ID is also supported. No sports team is preselected. Last score is displayed team-first. Requests use public, undocumented ESPN endpoints, with a 15-minute cache while the page is active. The parser attempts adjacent seasons when data is missing. Upcoming events not published by ESPN remain blank. No paid key is required; access, schema, CORS and future service availability are not guaranteed.
- Cameras: choose **stream-capable** camera entities, not snapshot-only entities if you want live video. Camera images use HA's existing entity picture URL and refresh about every 30 seconds while displayed. The native More Info dialog opens the stream if supported. HA authentication and camera integration determine access; snapshots and streams never go to the sports/weather provider. Missing or broken images show a placeholder. Do not publish camera entity mappings or snapshots.
- Media: controls are capability-gated using supported_features. Volume is a slider when volume_set is supported, otherwise up/down when available. Some integrations lack artwork or transport controls. Native More Info remains available. The card does not start a stream or execute a service until the user taps a control.
- Current Weather shares the selected ticker location. Home defaults use configured HA weather/sun entities and optional extra weather sensors. Alternate locations use Open-Meteo (only location coordinates/query are sent); pressure and other data appear on the weather page, not in the default ticker. Missing fields use a dash. The alternate weather service's use and attribution terms apply.

## Theme engine

The theme registry (`HS_THEMES`) and `data-theme` scoped CSS separate presentation from entity state, the page registry, service handlers and preferences. WeatherStar remains the default. The LCARS-inspired theme uses original CSS geometry, colored panels, different fonts, navigation and ticker styling; no Star Trek assets are bundled. To create a theme, register a stable ID and label, add scoped styles for shared screen regions and controls, and test every screen in landscape and portrait. Future design work can extract themes into independently packaged style modules and add per-theme graphics. The current engine uses one JS resource; visual refinements are expected. Animated fans, sun, drifting clouds and precipitation are CSS/SVG; reduced-motion preferences are respected for weather animations.

## Distribution and privacy

The project is not yet published to GitHub or Marketplace. A local Git bundle is provided separately with v1.0.0 and v1.1.0 tagged commits and a generic example. Do not commit the personalized dashboard YAML, live screenshots, fonts or tokens. Review third-party asset redistribution permissions, ESPN/Open-Meteo terms, naming and licensing before publishing publicly. The bundled code has no declared public license yet; choose one before distribution.

## Future editors and simpler updates

See [editor concepts](docs/EDITOR-CONCEPTS.md) and the [proposed update workflow](docs/UPDATE-PLAN.md). These are design documents, not implemented features.

## Validation and rollback

Node syntax and Chromium simulated-state regression checks passed for the original five pages plus the four additions, theme switching, page filtering/reordering, entity selectors, media commands, camera More Info events, swipe pointer events, and mocked sports results. The actual HA Companion app, installed swipe extension, live camera feed, media player integrations and ESPN/Open-Meteo browser access have not been end-to-end tested. Only simulated commands were executed during development. No HA configuration or devices were changed remotely. The dashboard is not a primary security or weather-alert system. See `ROADMAP.md`, `docs/EDITOR-CONCEPTS.md` and `TEST-REPORT.md`.
