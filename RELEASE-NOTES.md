## Version 2.2.0

- Upgrade existing static dashboards in place: add dedicated Ticker Settings, Timers, Timer Settings and Credits views while retaining existing cards and configuration.
- Create or reconfigure a HomeStar dashboard with an independent fresh profile, an independent copy of another dashboard, or shared settings with another dashboard. Copy uses the complete effective source configuration, including original dashboard-defined room mappings and entity choices.
- Complete dashboard JSON export and independent restore; legacy preference backups remain supported.
- Discover lighting-labeled and clearly named switch-controlled fixtures; retain explicit saved selections and exclusions. Review new suggestions before using room-wide controls.
- Dedicated timer controls, selected native/Alexa timer countdowns, configurable active-only/always/disabled slideshow page, duration presets, optional estimated expiration alerts and ticker integration.
- Dashboard and actual installed Companion version displayed at the top of Settings. Credits appear only in their dedicated view.
- Companion remains at 2.1.0. No backend change, dependency bump or restart required for this dashboard-only release.

Before upgrading, export your existing preferences and back up Home Assistant. On an existing static dashboard, open Settings → Dashboard configuration & profiles → Upgrade dashboard views, approve the backup and navigation change, then reload. On a new or existing community dashboard, choose Copy, Share or Fresh explicitly. Copy snapshots can contain personal configuration and are visible to users allowed to read the destination dashboard. Alexa commands are unverified on real devices; native timers require existing timer helpers. Local expiration alerts are estimates, not confirmation of ringing or cancellation.
