# The Home Channel / HomeStar 4000+

A full-screen rotating interactive Home Assistant dashboard inspired by classic local weather broadcasts. Runs as a frontend custom card without Docker, an additional server, public HA exposure, or long-lived access tokens. Version 1.2.0 adds flexible calendars, graphical lighting configuration, a richer LCARS theme, dense media/camera grids and more robust mobile navigation.

## Screens

| Screen | What it does |
|---|---|
| Indoor Conditions | One or two thermostats; room temperature and humidity with configurable averaging and unavailable/dead-battery fallback |
| Lights On | Room-organized individual lights, native/virtual fixtures, room and fixture controls |
| Fans | Animated icons, on/off, speed and native controls |
| Doors & Locks | Open doors, unlocked locks and unavailable security sensors; status only |
| Calendar | Select multiple calendars, 1–5 days including today, timed/all-day events and calendar-source labels |
| Now Playing | Up to 10 players per set, artwork, track, artist, album and status; tap for native controls |
| Cameras | Up to 12 cameras per set, three-minute snapshot buckets, native live dialog where supported |
| Sports Scores | Selected teams, last completed game and next scheduled game with dates, opponents and available scores |
| Current Weather | Location, animated icon, temperature, wind, humidity, dew point, visibility and pressure where available |

## Installation

1. Copy `homestar-4000.js` to `/config/www/` using File Editor or Studio Code Server. For a new install, create the `www` folder if necessary.
2. In Settings > Dashboards > Resources, register `/local/homestar-4000.js?v=1.2.0` as a JavaScript module. On upgrade, edit the existing resource (do not duplicate it); remove leading/trailing whitespace.
3. For a new dashboard, use the included `dashboard.example.yaml` in its Raw configuration editor. This generic example uses illustrative entity IDs: replace these, or choose actual entities in Entities. The main card requires `climate` and `rooms` (an empty room array is allowed). The main card, Entities, Lighting Groups and Room Mapping views share the same base configuration. Keep `swipe_nav: {enable: false}` at dashboard root to disable the installed swipe-navigation extension for this dashboard only.
4. Save and refresh Home Assistant. Six dashboard views are included: HomeStar, Settings, Entities, Sports, Lighting Groups and Room Mapping.
5. Optional: obtain Star4000 fonts from [TWC Classics](https://twcclassics.com/downloads.html), subject to their terms. Install original `Star4000.ttf`, `Star4000 Large.ttf`, `Star4000 Large Compressed.ttf` and `Star4000 Extended.ttf` in `/config/www/homestar-fonts/`. The existing fonts can be retained. No fonts are bundled; fallbacks work.

## Upgrade from v1.1.0

Back up the current JS and dashboard raw YAML. Replace JS and update the resource URL to `/local/homestar-4000.js?v=1.2.0`. Update dashboard YAML with the two new editor views, using the same base configuration. Existing single-calendar `calendar` remains supported; optional `calendars` and `calendar_days` override it. Defaults remain three days. The localStorage key has not changed: successfully saved preferences, entities, themes, location, branding and page ordering remain on the same browser/origin. Do not clear site storage or restore defaults. Settings are browser-local, so unsaved settings or settings on another device cannot be recovered. Camera/media/calendar changes now save immediately. Other entity edits require Save changes. No changes to HA devices or automations are made on install. Rollback: restore the prior JS/YAML and resource URL, using a cache-busting query value if needed.

## Use

- Navigation: Left/right arrow or horizontal swipe inside HomeStar moves between information pages. Up/down or the title opens the page list. Space or the footer play/pause button pauses/resumes. Tapping an entity opens its HA native More Info dialog and pauses the slideshow. Tapping HA tabs switches dashboard views. Native OS edge gestures and parent capture-phase event handlers may be outside the card's control.
- Settings: change branding, scanlines, time format, duration, fade, theme, weather location and ticker. Select and reorder pages by drag handle or arrow controls. Motion setting defaults to On to restore ticker/icon motion even if the device reports Reduce Motion; choose Follow device setting or Off to suppress it. Restore defaults clears local overrides, so do not use it during an upgrade unless intended.
- Entities: select thermostats, room sensor sets, individual lights, fans, security contacts/locks, media, cameras, calendars and ticker entities. Camera/media/calendar choices and calendar days save immediately, with visible selected counts. Other edits require Save changes. Separate lighting editor overrides are preserved by unrelated entity saves.
- Calendar: select any available calendar entities and 1–5 days (including today). Merged events retain source labels when multiple calendars are selected. Individual request failures display a warning without hiding successful calendars. Times use the HA time zone.
- Lighting Groups: edit existing HomeStar fixture definitions, add native groups or virtual groups, rename, assign display room, select virtual members and remove a definition. Native group membership is read-only. Empty/overlapping/invalid groups cannot be saved. Existing definitions load automatically from YAML or saved overrides. See [lighting configuration](docs/EDITOR-CONCEPTS.md).
- Room Mapping: move a fixture and its members together, assign individual lights to display rooms, add room labels and filter assignments. Moving a member separately may split a fixture, so it displays as individual lights until reunited. These changes do not modify HA areas or native groups. Save explicitly. Stale edits are rejected instead of overwriting newer lighting changes.
- Cameras: choose stream-capable entities if you want live video. Up to 12 thumbnails per set, no grid scrolling; next/previous set buttons reveal more cameras and pause the slideshow. Snapshot URLs are cached per three-minute bucket; the camera integration and browser determine actual fetch timing. Tap to open native More Info live video if supported. Missing images show placeholders. No camera data goes to sports/weather providers.
- Media: up to 10 devices per set, artwork, track, separate artist/album and status. Tap a tile for native volume/playback controls. More devices are available via next/previous set controls. Inline transport and slider controls were removed to fit more players. Artwork/metadata and native control availability depend on HA integration support.
- Sports: select a league and filter built-in team names or abbreviations immediately. Find teams searches the remote directory. Manual abbreviation or ID is optional. Built-in catalog covers many NFL/NBA/MLB/NHL/MLS teams plus a starter selection for college, WNBA and Premier League; not an exhaustive/live roster list. No team is preselected. Non-numeric abbreviations resolve through ESPN's team detail endpoint, numeric catalog IDs skip that request. Public ESPN schedules are unofficial, cached for 15 minutes, and adjacent seasons are tried when necessary. Missing scores/dates are not fabricated. The offline directory does not require ESPN access, but game data does. See the optional relay below.
- Current Weather follows the ticker weather location; home uses configured HA weather/sun and optional weather sensors. Alternate locations use Open-Meteo; only location query/coordinates are sent. Missing readings use a dash. Ceiling and feels-like rows are omitted.

## Theme engine

The `HS_THEMES` registry, `data-theme` and `data-page` scoped CSS keep presentation separate from page registry, entity controls and state. WeatherStar remains default. LCARS now includes a functional navigation rail, nine subsystem palettes, page-specific panels, status labels and live counts. No Star Trek assets are bundled. Additional themes can register stable IDs and styles. More elaborate subsystem-specific graphics and layouts remain future refinements. Animated fans, sun, clouds, rain and the ticker respect the HomeStar motion setting.

## Optional sports relay — if direct browser access fails

The offline directory fixes team selection but cannot provide live scores offline. If ESPN requests fail in your browser, merge the included `sports-relay.example.yaml` into your existing `configuration.yaml` under `rest_command:` (do not create duplicate root keys). Back up the config, validate it, then restart/reload REST commands using normal HA methods. HomeStar detects `rest_command.homestar_espn` and calls it through HA's authenticated WebSocket API. The action sends only GET requests to a fixed ESPN HTTPS host, with a strictly allowlisted league/team/schedule path; it never sends HA entity data. This avoids browser CORS restrictions without another server or paid API key. HA itself must still reach ESPN. The optional relay is not installed automatically.

References: [Home Assistant RESTful Command](https://www.home-assistant.io/integrations/rest_command/), [WebSocket API](https://developers.home-assistant.io/docs/api/websocket/), [ESPN endpoint reference](https://github.com/ahump20/public-espn-api), [public team ID reference](https://github.com/silasmcnutt/Sports-Calendar-Creator#team-ids). Team directory entries are factual names/identifiers rather than live roster guarantees. ESPN's undocumented endpoints may change or be blocked.

## Distribution and privacy

Source is maintained in a private GitHub repository. The generic YAML is intended for eventual distribution; the personalized dashboard YAML, live screenshots, fonts and tokens should not be published. Formal GitHub releases, Marketplace/HACS packaging and asset redistribution/license review remain future work. See [the roadmap](ROADMAP.md) and [the update architecture](docs/UPDATE-PLAN.md).

## Validation and rollback

See [test report](TEST-REPORT.md). Node syntax and Chromium mock-state baseline/v1.2 regression tests passed. Real iOS Companion/WebKit, Android Fully Kiosk, native HA camera/calendar/media behavior and ESPN/relay access remain unverified. No live configuration or device commands were changed remotely. The display is not a primary security or weather-alert system. Keep previous JS/YAML for rollback.
