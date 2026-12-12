# Expanded animation asset library

Original editable vector assets. Existing Alex, Maya, Daniel and legacy references are unchanged. All new source assets are in GitHub; do not create permanent duplicate Drive libraries.

- 10 human characters, with adult, older, teenage and child silhouettes and clothing. Do not associate body shape, skin tone, age or occupation with personality or moral worth.
- 10 environments with named background, midground and foreground groups; design units 1080 x 540. Crop or extend for portrait staging.
- 12 isolated transparent props.
- 6 isolated transparent effect overlays.

Characters have nested named upper arm, forearm, hand, thigh, shin, foot, torso and head SVG groups. Their transform translations give local pivots; apply rotation after translation, preserve hierarchy, and verify foot contact. Eyes, brows and mouth are editable elements. These are front-view rest-pose assets, not completed multi-angle character rigs. No automatic IK, lip sync or walk cycles are included. Effects are static source overlays, not rendered animations.

Use Expanded_Asset_Catalog.json for discovery. Pick a coherent cast and environment for each story, preserve identities across scenes, render test poses and inspect contrast at phone size. Existing Python engine does not automatically load SVGs; implement and test compositing before using the new library in production. No publishing schedule, Drive files or original character assets are changed by this commit.
