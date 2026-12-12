# Animation Assets

Private reusable animation asset library for Mind in Motion. Original reference sheets, backgrounds, props, prototype animation code, and licensed music. Reference sheets are not finished articulated rigs. Preserve character identities and verify all required assets before rendering. Do not silently substitute assets or voices.

## Volume 2: expanded visual assets and offline web tools

- 12 new human designs in four stylized views each: `characters/volume2/`.
- 16 portrait scene plates: `backgrounds/volume2/`.
- 8 props: `props/volume2/`.
- Open [Asset Studio](web/index.html) from a local clone; see [quickstart](docs/Volume2_Quickstart.md).
- [Machine-readable catalog](manifests/Volume2_Asset_Catalog.json).

Browser previews and rest poses are not full skeletal animation or Python-renderer integration.

## Current human visual standard (supersedes prototype styling)

Use [the human production catalog](manifests/Human_Production_Catalog.json) and [human visual standard](docs/Human_Visual_Standard.md). Alex, Maya, Daniel and painted supporting characters are canonical. Simplified SVG prototype characters are not approved for production. The [pose studio](web/motion-preview.html) and [scene composer](web/composer.html) now use the original human references rather than the vector cast.

## Volume 3 visual asset expansion

Six new scene plates and ten transparent props/signs are available in [Volume 3 gallery](web/volume3.html) and [catalog](manifests/Volume3_Asset_Catalog.json). Additional illustrated human references are distributed separately as `animation_asset_expansion_volume3.zip`; extract into the repository root and review before production. The gallery discovers the imported manifest when served via local HTTP. This update intentionally excludes voices, videos and skeletal rigging.
