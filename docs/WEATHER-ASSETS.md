# Optional authentic WeatherStar 4000+ assets

HomeStar v1.4.0 loads the actual animated current-condition GIF filenames used by upstream [netbymatt/ws4kp](https://github.com/netbymatt/ws4kp/tree/main/server/images/icons/current-conditions), not recreated lookalikes, when installed locally. The TWC Classics download page (https://twcclassics.com/downloads.html) explicitly restricts its assets to personal projects; therefore these assets and fonts are **not bundled** in HomeStar or its GitHub repository. Verify permission independently before distributing any asset publicly. The upstream repository's code license does not automatically establish rights to all third-party artwork.

## Automatic installation (optional Companion)

1. Install and configure the optional [HomeStar Companion](https://github.com/danupshaw/HomeStar-4000-Companion) integration.
2. As a Home Assistant administrator, open HomeStar Settings → Optional WeatherStar assets. Review the original terms and source credits. Check installed assets if desired; this does not download anything.
3. Confirm that this is for private, personal use and agree not to redistribute or incorporate the assets into any publicly released package or project, then select Download and install missing assets. Companion downloads the known files directly from a pinned revision of upstream WS4KP; HomeStar does not host or bundle them. The upstream terms do not grant permission for public redistribution or public projects. The option is never preselected and downloads never start merely by opening the dashboard.
4. Review the installed, skipped and failed counts. Retry if needed; reload HA's browser/app after success. Existing files are preserved, including manually installed TTFs. The upstream revision supplies three compatible WOFF families (regular, large, extended), 23 current-condition GIFs and five lunar GIFs. The separate compressed TTF is not supplied by this upstream revision; the existing fallback remains available. Existing files are detected by name, not verified or replaced.

Files are saved directly into the two existing local asset folders under HA's `www` directory. HA serves these files under `/local/`; do not expose a personal-use installation publicly. No asset bytes are bundled in either repository. The source revision and expected Git blob digests are recorded in Companion's installer. Assets can be removed manually by the owner; Companion uninstall does not remove them. Public distribution of the installer itself remains subject to the asset-rights review before stable release.

## Manual installation (no Companion required)

For personal use:
1. Download the upstream WeatherStar 4000+ source ZIP from https://github.com/netbymatt/ws4kp (Code → Download ZIP), or obtain the matching original current-conditions icons from TWC Classics where available.
2. In HA File Editor or Studio Code Server, create `/config/www/homestar-weather/`.
3. From the upstream archive, copy the `.gif` files from `server/images/icons/current-conditions/` directly into that folder. Do not copy other files or nest the entire source tree. Filenames are case-sensitive.
4. Confirm `/local/homestar-weather/Sunny.gif` opens from your HA origin, and similarly `Clear.gif`.
5. Reload HomeStar; Settings → Dashboard shortcut / weather animation options → Use locally installed WeatherStar animated icons is on by default. WeatherStar Classic uses the available pack when motion is enabled. LCARS retains its own weather graphics. When motion is disabled, use the built-in static fallback; on a missing GIF, use the built-in graphic. Refresh after installing a previously missing asset.

Supported GIF mappings: Sunny.gif, Clear.gif, Mostly-Clear.gif, Partly-Cloudy.gif, Cloudy.gif, Fog.gif, Rain.gif, Shower.gif, Thunderstorm.gif, Freezing-Rain.gif, Light-Snow.gif, Sleet.gif, Windy.gif. Other variants can be refined in later builds. No third-party hotlink requests are made by HomeStar for these GIFs.

For fonts, obtain the permitted Star4000 font files from the source and copy them into `/config/www/homestar-fonts/`. Supported upstream WOFF names are `Star4000.woff`, `Star4000 Large.woff`, and `Star4000 Extended.woff`; existing TTF names continue to work. Copy moon GIFs from the upstream `server/images/icons/moon-phases/` folder into `/config/www/homestar-weather/`.
