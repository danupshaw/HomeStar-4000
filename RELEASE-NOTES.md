## HomeStar 4000+ 2.4.0

**Back up Home Assistant and export your dashboard before updating.** Reload after installation. In Settings → Dashboard configuration & profiles → Review saved references, confirm the correct registry entries for each group. Legacy and imported selections without matching registry proof stay inactive until reviewed. Keep all recovery files private.

- Follow renamed entities, preserve display order and separate shared selections from browser overrides.
- Track individual countdowns and upcoming alarms across HomeStar views. Enable visual alerts in Timers & Alarms settings. Acknowledging an alert only clears it on this display.
- Open a timer to preview a targeted Alexa request when HomeStar can distinguish it. Check Alexa for the actual result. Turn on **Include reported paused timers** to see paused timers again.

Monitoring runs while HomeStar is active. Closing, suspending or disconnecting the dashboard may cause missed alerts. Alexa timers keep running independently. No Companion update or additional integration is required.

## Verification

This regular development release uses automated Marketplace validation and simulated Home Assistant browser tests, including a populated 2.3.1 upgrade. Live Marketplace installation, the update dialog, iOS behavior and Echo voice interpretation require separate acceptance. See the test report and migration guide before deployment.
