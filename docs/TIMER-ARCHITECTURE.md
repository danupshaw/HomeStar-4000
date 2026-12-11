# HomeStar timer architecture for 2.4.0 development

Home Assistant Marketplace 2026.12.2 recognizes HomeStar as a dashboard plugin and installs its JavaScript under `/config/www/community`. Companion is an integration installed under `/config/custom_components`. The existing dashboard entry installs and registers a frontend resource. A file included in that plugin package cannot run as a Python integration from that directory. A separate Home Assistant integration or another Home Assistant-managed execution mechanism is needed for unattended processing. Companion remains optional and its released version continues to handle sports and weather assets.

The frontend now reads individual timer records with one projection for the rotating screen, dedicated view and ticker. It reads both structured lists, reconciles by timestamp and version, and uses registry device identity with notification identity to distinguish simultaneous timers. Expired records left ON cannot displace future countdowns. Legacy anonymous records retain a single countdown fallback. A structured empty queue overrides a stale aggregate timestamp. Timer creation, alarm creation and scheduled alarm cancellation still use the selected Echo. Generic timer stop has been removed because it can affect multiple timers. Individual physical timer controls are pending verification and implementation.

## Provider source review

Alexa Media Player v5.24.1 exposes full timer records in `sorted_all` and `sorted_active` when its notification list is populated. Its Home Assistant timestamp callback emits `alexa_media_notification_event` with the first active record. This event is useful for reconciliation and arrival-delay diagnostics. It cannot independently establish audible ringing. Upstream `media_player.py` handles `custom` through `run_custom` and derives the integration device name from Amazon `accountName`. Keep user aliases separate when constructing and verifying commands.

- [Timer sensor source](https://github.com/alandtse/alexa_media_player/blob/v5.24.1/custom_components/alexa_media/sensor.py)
- [Media player source](https://github.com/alandtse/alexa_media_player/blob/v5.24.1/custom_components/alexa_media/media_player.py)

## Remaining integration

Port the remaining registry transitions, deadline scheduling, event correlation, scoped persistence and command tracking from the Companion development implementation. Validate sensor-to-device identity and permission handling before enabling deliberately selected command variants. Alert acknowledgment is independent from provider clearing and physical dismissal. The current slideshow alert requires browser execution and does not persist across restarts. The dedicated view does not yet own an expiration queue. No live commands were issued during development.
