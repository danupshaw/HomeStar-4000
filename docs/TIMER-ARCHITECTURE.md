# Foreground timer and alarm monitoring

The Marketplace plugin ships as one JavaScript resource. HomeStar tracks deadlines while a dashboard is running. It needs neither Companion nor a separate monitoring service. Companion supplies optional sports and weather features. Browser suspension, loss of connectivity and closure can interrupt HomeStar without stopping Alexa. Never rely on this display for an unattended alarm.

The expandable **Timer Monitor** in Timers & Alarms Settings shows the monitoring status and selected source count. The rotating page and timer creation form omit the explanatory text. The alert container appears only while notices are queued.

## Observation and recovery

The active user and dashboard profile share one foreground monitor across internal views. A short detach delay bridges page transitions. Registry and event subscriptions, reconnect handlers and scheduled callbacks are released on disposal. The monitor schedules absolute deadlines and a local 30-second continuity check. Existing Home Assistant state changes drive the projection. The deadline check issues no provider poll.

The slideshow, detail view, ticker and monitor use the same timer rows. Full Alexa queues take precedence over aggregate timestamps, including empty lists. Identity combines device and notification IDs. Older anonymous records offer a single display fallback. Native helpers use their registry identity. Alarm rows use the reported schedule. Paused timers have no running deadline. Late HA samples and older record versions are filtered during a session.

A compact tab snapshot holds observed IDs, deadlines, alert reasons and deduplication stamps. A browser-local fallback stores recent observations without the display's alert queue. Both are scoped by HA user and profile. They omit account names, speech, labels and raw events. Snapshots older than a day are ignored. Only deadlines within the last hour can produce recovered notices. Storage restrictions can disable recovery. Reloads, hidden pages, late callbacks and unavailable sensors introduce uncertainty. A passed deadline during a gap may represent a canceled, paused or changed timer.

## Evidence and actions

- An expected expiration is a local estimate. A matched notification reports the provider's scheduled event. Neither proves physical ringing. A missing event alone proves nothing.
- Home Assistant timer finish and cancellation events use the helper identity. Alexa Media Player's notification event supplies the sensor and the first active record, sometimes as a pair. Correlation checks the source, notification and deadline. Ambiguous or stale events cannot confirm an individual expiration.
- Acknowledgment removes a display notice. Clearing a queue, canceling a timer and silencing a speaker are separate observations. No automatic physical command runs during expiration or recovery.
- Individual Alexa requests require matching registry identities, the provider's device name and a unique label or original duration. The dialog previews the English request. The custom media service can return before Alexa acts. A newer matching state can confirm a pause, resumed countdown or queue clearing. Transport failure and missing confirmation have separate messages. There is no retry. Web Locks coordinate pending requests in supporting same-origin tabs. Separate displays keep independent alerts.
- Native controls, Alexa creation and next-alarm cancellation remain available. Scheduled cancellation checks that the displayed next time is still current. Voice parsing, locale, repeated schedules and incomplete queues can limit these actions. Use the Alexa app if targeting is unclear.

The [v5.24.1 sensor](https://github.com/alandtse/alexa_media_player/blob/v5.24.1/custom_components/alexa_media/sensor.py) exposes notification data. The [media player](https://github.com/alandtse/alexa_media_player/blob/v5.24.1/custom_components/alexa_media/media_player.py) derives the provider name from accountName and sends custom speech via run_custom. [Amazon timer help](https://digprjsurvey.amazon.com/csad/help/node/GVM2K9GDQKVHBLR4) documents basic voice operations. It does not guarantee compound instructions with a duration and speaker. Hardware acceptance remains open.

## Future provider boundary

Timer Tiger is planned separately. No external endpoint, service name or installation is assumed. The internal source selector allows one available, explicitly selected adapter and otherwise uses local projection. An eventual adapter must discover compatible HA capabilities, expose source health, current rows, dated events and history, and reconcile missed changes before taking authority. Use stable source, record and deadline keys across handover. Retain selection preferences, local acknowledgments and a single action dispatcher. Surface the active provider and fallback in settings. This release exposes only built-in monitoring.
