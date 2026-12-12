# Human character production standard

Alex, Maya and Daniel are the canonical style references. Use the original painted human proportions, realistic faces, detailed hair and hands, clothing folds and soft cinematic shading. Supporting adult and older characters use the same standard. No stick men, basic geometry, oversized round heads or whole-character sliding as a substitute for articulated animation.

The old simplified SVG prototypes are excluded from the active web asset index and the new production catalog. Their files remain in Git history and the repository to avoid breaking existing clones. They are not approved production assets. The reference-first composer uses original painted backgrounds and actual pose crops from the original sheets. For Maya and Daniel, select the crop manually in Human Pose Studio; no guessed crop coordinates. Alex/supporting-cast presets are starting points and require visual edge review.

For PNG export, run `python3 -m http.server 8000` from the repository root and open `http://localhost:8000/web/motion-preview.html`. This allows same-origin canvas exports without external services. A crop still needs background removal and separate body parts before production animation; no claim of finished skeletal rig, lip synchronization, or new hand-painted replacement cast.

Read `manifests/Human_Production_Catalog.json` before selecting character assets. Do not fall back to simplified figures if a human rig is unavailable. The existing renderer is not modified by this change and must be integrated separately before automated publication.
