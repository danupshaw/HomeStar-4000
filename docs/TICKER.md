# HomeStar Ticker Settings

Open **Settings → Open Ticker Settings** on an existing or community HomeStar dashboard. No dashboard recreation or YAML editing is needed. Preferences use the same shared-per-user and device-only synchronization as earlier versions.

## Display and preview

- **Enable ticker** hides the information bar without discarding its settings. A compact playback/shortcut strip remains usable.
- **Continuous scrolling** retains the classic broadcast style. **Stationary rotating messages** shows one eligible message for the selected interval. **Stationary full text** displays the full current content without animation; scroll vertically inside the ticker if needed.
- Adjust scroll speed in Weather ticker, scroll direction, separator, text/background colors, height, font size, and slideshow page visibility. No selected pages means all pages. Use Restore theme ticker styling to revert custom dimensions and colors.
- The sticky preview uses the same message assembly as the slideshow. The full content overview shows every currently eligible message in order, with its source and priority status. Pause, Previous, Next and Replay affect only the preview. The preview is available when the master ticker is disabled. Theme colors in the preview are approximations unless custom colors are set.
- If HomeStar's motion setting follows the device, reduced motion is respected.

## Information sources

Each source can be independently enabled; drag handles or arrow buttons change display order. Weather, custom text, and previously selected ticker entities are preserved by default. Other sources are opt-in.

| Source | What it displays |
|---|---|
| Weather & solar | Existing weather fields and configured home/alternate location. |
| Custom entity values | Selected Home Assistant states; optional safe placeholders {name}, {state}, {unit}. |
| Custom messages | Multiple text messages, optional day/time window, expiration, exact entity-state condition, priority. Times use HA's configured timezone. Overnight windows belong to their starting day. |
| Sports | Selected Sports teams and game types; shared ESPN/TeamTracker cache, stale live results omitted. |
| Calendar | Selected calendars' current/next event attributes; not a complete calendar agenda. |
| Birthdays / anniversaries | Selected date helpers recur annually. |
| Countdowns | Days to selected dates. |
| Active timers | Native active timers, optional paused timers, selected future Alexa timer timestamps. Idle/expired/unavailable timers are omitted. Alexa timestamps indicate inferred countdowns, not confirmed ringing. |
| Security | Selected open doors/covers and unlocked locks only. |
| Climate | Selected thermostat temperature and HVAC action. |
| Now playing | Selected players that are actively playing. |
| Energy / maintenance / news | Selected existing HA sensor/helper states; optional text formatting. No independent RSS downloader or external news API. |

For security, calendars, media, and other personal data, choose only entities appropriate for your display. Unavailable states and ineligible messages are omitted. Use priority only for messages that should appear first. The preview does not automatically show excluded/scheduled-out messages.

## Dashboard shortcut

In main Settings, uncheck **Show dashboard shortcut** to hide it while keeping the destination and icon. Re-enable it to restore the same shortcut.

## Switch-controlled lights

Open **Entities → Switch-controlled lights**. Select individual switches that actually operate fixtures. Select suggested lighting switches is an explicit selection aid based on HA labels and entity names, not a guarantee of what the switch controls. Review the list before saving; do not select appliances, relay power controls, indicator LEDs or soft switches that are not intended as lights. The room defaults to the HA area; you can override it in Room Mapping. Mixed-domain virtual fixtures and room controls use appropriate HA actions. Existing light exclusions, group definitions, room overrides and individual selections are retained. No Home Assistant entity registry or device configuration is changed.
