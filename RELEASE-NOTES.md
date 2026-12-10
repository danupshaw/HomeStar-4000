## Version 2.1.0

- New dedicated Ticker Settings page, accessible from existing and community dashboards without recreating them.
- Master ticker switch; continuous scroll, rotating messages and stationary text; live preview with full ordered content and playback controls.
- Reorder and enable weather, selected entity values, multiple custom messages, sports, calendars, birthdays/countdowns, active timers, security, climate, media, energy, maintenance and existing HA news/RSS entities. Configure custom message schedules, conditions, expiry and priority. Choose page visibility, separator, direction, timing and appearance.
- Independently hide the dashboard shortcut without losing its destination or icon.
- Select switch-controlled lights explicitly, with label/name-based suggestions, inherited Home Assistant areas, and mixed light/switch fixture and room controls. Existing light groups, selections, exclusions and room overrides are preserved. Never automatically select appliances or power-control switches.

Before updating, back up Home Assistant and export HomeStar settings. After updating, open Settings → Ticker Settings and Entities → Switch-controlled lights. Review suggested switches before saving. Existing ticker behavior is preserved until new options are enabled. Native active timers and selected Alexa timestamp sensors are read-only ticker sources; separate Timers page, Alexa timer control, and expiration navigation are future features. News/RSS uses configured Home Assistant entities, not a built-in external feed reader.
