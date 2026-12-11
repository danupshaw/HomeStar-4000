## HomeStar 4000+ 2.3.1 — Alexa timer countdown recovery

Regular numbered development update. Back up preferences, update in place and reload the browser. Companion 2.1.0 is unchanged; no dashboard recreation or migration is required.

- Use the earliest future expiration reported in Alexa Media Player's active timer details when available, instead of a stale next-timer timestamp that can hide successfully created timers. Fall back to the ordinary timestamp for integrations without usable details.
- Keep the existing native timer and Alexa command paths, alarm creation/cancellation, selection and profile settings. Countdown, ticker and timer controls share the corrected timer lookup. Estimated expiration tracking recognizes a newer countdown on the same Echo without treating it as the previous timer.
- Clarify that starting an Echo timer sends a command and that sensor confirmation may take time; avoid duplicate requests.

Development release, not a public-readiness declaration or Marketplace catalog submission. The next future timer is shown per selected sensor; this is not a full queue editor. Alexa sensor reports and estimated expiration do not prove audible ringing or successful cancellation. Live acceptance and update-dialog verification remain pending.
