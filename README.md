# The Home Channel / HomeStar 4000+ (v1.0.0)

A WeatherStar-inspired Home Assistant frontend card. This commit preserves the exact v1.0.0 JavaScript from the original installation; the example configuration is generic and contains no private household mappings.

## Screens

Indoor Conditions (thermostats and sensor averaging), Lights On (fixture and room controls), Fans, Doors & Locks, and 3 Day Calendar. Live ticker and clock, keyboard and swipe navigation, scan lines, and per-browser settings.

## Install

Copy `homestar-4000.js` to `/config/www/`, register `/local/homestar-4000.js?v=1.0.0` as a JavaScript module under Settings > Dashboards > Resources, then create a new dashboard and paste `dashboard.example.yaml` into its raw editor. Replace the example entity IDs with your own or select them using the Entities tab. The Settings tab configures display and ticker behavior. Use arrow keys/swipes to move screens, tap the title for the menu, and tap the footer icon to pause/resume. Tap entities for native controls.

Optional Star4000 fonts must be obtained separately, subject to their terms. No third-party fonts, actual household configuration, tokens or screenshots are included. This is an unpublished development repository; review licensing before making it public.
