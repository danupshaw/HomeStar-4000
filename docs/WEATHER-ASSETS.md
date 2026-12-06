# Optional authentic WeatherStar 4000+ current-condition animations

HomeStar v1.4.0 loads the actual animated current-condition GIF filenames used by upstream [netbymatt/ws4kp](https://github.com/netbymatt/ws4kp/tree/main/server/images/icons/current-conditions), not recreated lookalikes, when installed locally. The TWC Classics download page (https://twcclassics.com/downloads.html) explicitly restricts its assets to personal projects; therefore these assets and fonts are **not bundled** in HomeStar or its GitHub repository. Verify permission independently before distributing any asset publicly. The upstream repository's code license does not automatically establish rights to all third-party artwork.

For personal use:
1. Download the upstream WeatherStar 4000+ source ZIP from https://github.com/netbymatt/ws4kp (Code → Download ZIP), or obtain the matching original current-conditions icons from TWC Classics where available.
2. In HA File Editor or Studio Code Server, create `/config/www/homestar-weather/`.
3. From the upstream archive, copy the `.gif` files from `server/images/icons/current-conditions/` directly into that folder. Do not copy other files or nest the entire source tree. Filenames are case-sensitive.
4. Confirm `/local/homestar-weather/Sunny.gif` opens from your HA origin, and similarly `Clear.gif`.
5. Reload HomeStar; Settings → Dashboard shortcut / weather animation options → Use locally installed WeatherStar animated icons is on by default. WeatherStar Classic uses the available pack when motion is enabled. LCARS retains its own weather graphics. When motion is disabled, use the built-in static fallback; on a missing GIF, use the built-in graphic. Refresh after installing a previously missing asset.

Supported GIF mappings: Sunny.gif, Clear.gif, Mostly-Clear.gif, Partly-Cloudy.gif, Cloudy.gif, Fog.gif, Rain.gif, Shower.gif, Thunderstorm.gif, Freezing-Rain.gif, Light-Snow.gif, Sleet.gif, Windy.gif. Other variants can be refined in later builds. No third-party hotlink requests are made by HomeStar for these GIFs.
