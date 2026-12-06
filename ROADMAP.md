# HomeStar roadmap

## v1.9.0 testing candidate — direct-link distribution

- Marketplace dashboard package with a registered community dashboard strategy, automatic discovery and graphical setup, six existing views plus Credits and manual-install migration.
- Optional separate [HomeStar Companion](https://github.com/danupshaw/HomeStar-4000-Companion) integration: restricted ESPN relay, bounded shared cache, GUI setup, compatible with previous manually configured relays. Existing TeamTracker and direct ESPN fallbacks remain.
- Optional authentic asset installer: direct pinned upstream downloads via Companion with administrator consent, local status, no overwrite, and built-in fallbacks. Validate live download/install and asset rights before stable release.
- Versioned release workflow, validation workflows, privacy review, public documentation, and manual publication gate. No default catalog submission. Fresh installation and live upgrade testing required before stable release.

## v2.0.0 stable-release acceptance

- Verify Marketplace direct-link install and update from one version to another on supported HA; check resource registration, duplicate resource prevention and rollback.
- Create a fresh strategy dashboard with no YAML, test a home with no thermostat, and test discovery/permissions as administrator and non-admin. Confirm selection persistence, mobile/kiosk behavior, custom icons, weather assets and user/device isolation.
- Install, configure, unload, reload and update Companion on a real HA installation; check successful ESPN response, legacy relay and TeamTracker fallback, cache recovery and error handling. Validate HACS and hassfest checks; record test versions and logs.
- Review public Git history and source/asset rights; no household-specific configuration, tokens, camera images or other private content. Validate final screenshots with simulated data. Confirm branding and third-party service terms; MIT approved. Then publish formal releases; catalog submission explicitly deferred.

## Future

- Modern Habitat: Concept B, Hemma and UI Lovelace Minimalist inspiration. Light/dark, efficient card surfaces and native controls; avoid Material Rounded, Home Style, Nordic, conventional iOS and Bubble theme as visual foundations. Provide concepts first.
- Separate Liquid Glass-inspired theme with translucent surfaces, legibility, reduced-motion/transparency and low-performance fallbacks; no proprietary artwork.
- Further data-driven LCARS graphics and Master Systems Display.
- Dedicated sports game detail, richer camera detail and optional motion/doorbell interruption; wider sports coverage when appropriate.
- Astronomy detail and more precise ephemeris if needed. Current weather includes estimated lunar illumination and solar times.
- Native Apple TV/tvOS and Siri Remote navigation; optional background music decision deferred.
- Other theme ideas: The Lord of the Rings, Studio Ghibli, OutKast ATLiens, Calvin and Hobbes, The Great Wave, Atlanta street-art inspiration, Firefly, NES Zelda/Mario/Mario 3, SportsCenter-style graphics; all subject to asset and branding review.
- Future Marketplace catalog submission only after explicit approval.
