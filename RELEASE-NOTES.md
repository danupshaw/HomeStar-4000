## HomeStar 4000+ 2.2.1 — development testing update

For existing testers: back up your dashboard settings, install the update in place, then reload the browser. No Companion update or dashboard recreation is needed.

- Optimize lighting group and room mapping editors to avoid repeated candidate scans and redundant rebuilds.
- Collapse main Settings sections except Display & playback; preserve profile copy/share/fresh choices.
- Group timer sensors by registered device, make device checkboxes visible, automatically match unambiguous Alexa speakers, and clarify timer expiration controls.
- Move ticker speed into live preview and weather ticker immediately below; clarify all versus selected slideshow pages.
- Improve mobile layout, prevent ticker preview overlap, replace Entities navigation with a compact dropdown, and repair Top and floating action controls.
- Preview and explicitly import preference backups with adjacent feedback. Reduce synchronization request bursts and pause shared writes on connection failure.

Testing release only. Companion remains at 2.1.0. Real-device performance, iOS scroll geometry, shared-settings recovery and Alexa actions require live acceptance testing. Distributed as a regular numbered release for convenient custom-repository updates. This is not a declaration of public readiness or a Marketplace catalog submission.
