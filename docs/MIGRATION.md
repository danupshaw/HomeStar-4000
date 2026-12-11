# Dashboard migration and profiles

## Existing dashboards
A custom card update changes JavaScript, not the stored Lovelace view structure. On an existing static dashboard, open Settings → Dashboard configuration & profiles → Upgrade dashboard views. Read the confirmation; HomeStar exports a complete recovery backup before saving, checks for concurrent dashboard edits and verifies the saved config. Reload. This preserves original cards, fields and navigation, adding missing Ticker Settings, Timers, Timer Settings and Credits. An administrator is required. Community strategy dashboards generate these views automatically.

## Profiles
When creating a dashboard, the new default is a fresh independent profile. Use the configuration selector, Load HomeStar dashboards, choose a source and Apply configuration choice before saving. Existing dashboards can change profiles in Settings. Copy takes a snapshot of the current user's complete effective settings, including the current browser's device-specific overrides, and gives the destination a new profile. Share uses the same profile keys; shared preference edits affect all dashboards linked to that profile, device overrides remain browser-specific. Foundational settings in static dashboard YAML are copied at link creation, not dynamically linked across future manual YAML edits. Fresh does not import existing preferences. Older dashboards keep the original legacy profile until explicitly changed. Copy snapshots are stored in the destination dashboard configuration; users with read access to that configuration can see those values. Review sensitive camera/calendar/entity selections before sharing a dashboard.

## Backup and restore
Export complete dashboard backup captures dashboard configuration plus effective preferences, profile, shared and device values. Keep it private. Restore complete backup as an independent profile replaces the current dashboard configuration after confirmation and downloads a recovery copy of its previous state. The source profile is not modified. Legacy version-1 preference-only backups still restore supported preference categories, but cannot contain original YAML fields that were never exported. If sharing a profile, a preference-only restore affects that shared profile. Never delete an existing dashboard to migrate it.

## Lighting
Switch fixtures are discovered using visible, non-diagnostic entity names or lighting labels. Device labels alone are used for a single eligible switch, not arbitrary outlets of multi-channel devices. Soft switches, indicators and unrelated appliances are not suggested. In Entities, explicit saved switch selections override automatic discovery; an empty selection means none. Use automatic lighting discovery to return to suggestions. Review fixture membership and room mapping before bulk control. Security floodlights are native light entities and subject to explicit selections/exclusions. No registry changes.

## Timers
The dedicated Timers view shows active selected timers and optionally paused native timers; Timer Settings controls source selection, presets, slideshow visibility and local estimated expiration alerts. Native actions start, pause/resume, cancel, finish and restart existing HA timer helpers. Finish can trigger automations; destructive/restart actions require confirmation. To use Alexa, select its next-timer timestamp sensor and map the actual Echo media player. Start sends a custom voice command; stop timers is a broad command limited to the selected Echo and requires confirmation. No confirmed Alexa ringing or pause/resume support. Next-timer sensors may show only the next timer on a device. The ticker source can use the same selection or a separate explicit selection. Local alerts are based on countdowns observed on that display; acknowledging does not stop an alarm. No polling or additional backend integration is required.

## Versions
The Settings header displays the dashboard code version and Companion installed version from Home Assistant's update entity when available. Companion 2.1.0 remains compatible. Do not bump Companion for dashboard-only releases.


## 2.4.0 development checkpoint

The identity planning kernel remains a dry run. Existing YAML, shared preferences, browser overrides and profile exports retain their current format. A future migration must back up the complete effective configuration per scope and require historical registry evidence or explicit review before binding legacy entity references. The existing dashboard copy, share and navigation upgrade still use their current workflows.

The development branch adds normalized individual Alexa countdowns and withdraws the broad timer stop control. The preceding timer-control description applies to the released 2.3 series. See [timer architecture](TIMER-ARCHITECTURE.md) for current development behavior.
