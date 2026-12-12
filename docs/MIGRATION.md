# Dashboard migration and profiles

## Existing dashboards
A custom card update changes JavaScript, not the stored Lovelace view structure. On an existing static dashboard, open Settings → Dashboard configuration & profiles → Upgrade dashboard views. Read the confirmation; HomeStar exports a complete recovery backup before saving, checks for concurrent dashboard edits and verifies the saved config. Reload. This preserves original cards, fields and navigation, adding missing Ticker Settings, Timers, Timer Settings and Credits. An administrator is required. Community strategy dashboards generate these views automatically.

## Profiles
When creating a dashboard, the new default is a fresh independent profile. Use the configuration selector, Load HomeStar dashboards, choose a source and Apply configuration choice before saving. Existing dashboards can change profiles in Settings. Copy takes a snapshot of the current user's complete effective settings, including the current browser's device-specific overrides, and gives the destination a new profile. Share uses the same profile keys; shared preference edits affect all dashboards linked to that profile, device overrides remain browser-specific. Foundational settings in static dashboard YAML are copied at link creation, not dynamically linked across future manual YAML edits. Fresh does not import existing preferences. Older dashboards keep the original legacy profile until explicitly changed. Copy snapshots are stored in the destination dashboard configuration; users with read access to that configuration can see those values. Review sensitive camera/calendar/entity selections before sharing a dashboard.

## Backup and restore
Export complete dashboard backup captures dashboard configuration plus effective preferences, profile, shared and device values. Keep it private. Restore complete backup as an independent profile replaces the current dashboard configuration after confirmation and downloads a recovery copy of its previous state. The source profile is not modified. Legacy version-1 preference-only backups still restore supported preference categories, but cannot contain original YAML fields that were never exported. If sharing a profile, a preference-only restore affects that shared profile. Never delete an existing dashboard to migrate it.

## Lighting
Switch fixtures are discovered using visible, non-diagnostic entity names or lighting labels. Device labels alone are used for a single eligible switch, not arbitrary outlets of multi-channel devices. Soft switches, indicators and unrelated appliances are not suggested. In Entities, explicit saved switch selections override automatic discovery; an empty selection means none. Use automatic lighting discovery to return to suggestions. Review fixture membership and room mapping before bulk control. Security floodlights are native light entities and subject to explicit selections/exclusions. No registry changes.

## Upgrading to 2.4.2

1. Keep a backup. Update the existing Marketplace plugin in place. Start on the browser that last ran 2.4.1. Wait for shared preferences to finish saving before opening a second browser with the same HA account and profile. Leave site data intact.
2. Allow registry and preference loading to finish. Check the temperature, fan status, Now Playing, weather and previously selected timer sources. A stopped player or idle fan can still report a valid state.
3. Check **Settings → Dashboard configuration & profiles → Review saved references** if a source remains missing. Confirm only entries you recognize. If the registry is unavailable, reconnect before making changes. A source reporting unavailable can retain its correct identity.
4. Confirm a group only after checking its mappings. Keep the downloaded recovery file private. Original group recovery remains available on the browser that saved it. A full dashboard restore creates an independent profile. Foreign registry proofs require review.
5. In **Timers & Alarms Settings**, expand **Timer Monitor** for the current status, source count and [monitoring limitations](TIMER-ARCHITECTURE.md).

A display failure on 2.4.0 alone does not require a restore. Keep the original configuration, site data and backups. The dashboard migrates registry metadata automatically. Shared selections follow their registry entries across browsers while device-specific overrides remain local.

If an address was reused before tracking started, expand **Inferred matches** in review. Check the current device against your own records and select the intended entry to confirm or correct the association. Once established, a missing registry identity will stay missing until it returns or you explicitly change the selection. A previously established key always takes priority over a 2.4.1 browser observation. If two browsers have different early observations, use the one with the earliest reliable history first.
