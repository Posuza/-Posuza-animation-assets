# Human cutout rig standard — continuous anatomy (v2)

## Scope
Apply to new or revised human character sprites, starting with Alex and Maya in `characters/rigs/coffee/`. Do not overwrite the original assets until a corrected rig passes visual QA. Daniel currently has a full-body image, not a complete set of separate rig parts.

## Observed defects
The supplied sheet_walk screenshot shows visible seams at the neck, knees and ankles. Inspection of the extracted Alex sprites shows the torso already has complete sleeves, hands are open with fingers pointing upwards, and head_forehead includes a hand in the head sprite. In rig.py and rig2.py the current pivots are estimated and some joint endpoints are close to the cropped edges. These assets need independent anatomy, not simply global resizing or transparent padding.

## Asset production rules
1. Start from a coherent full-body neutral human model in the intended proportions and costume; preserve face, hairstyle, clothing, width and palette across poses.
2. Keep the torso free of baked-in arms. Draw a separate pelvis and separately articulated shoulders, upper arms, forearms, wrists, hands, thighs, shins and feet. Preserve shoulder volume.
3. Paint actual hidden material beyond joints, not just empty canvas. As initial targets, extend each connecting end by 15–25% of the local joint diameter beyond the anatomical pivot. Increase overlap where flexion exposes a seam. Use rounded joint ends and matching color/texture; do not create hard dark socket outlines.
4. Paint neck into collar, upper arms into shoulders, forearms into elbows, wrist into cuff, thighs into pelvis, shins into knees, ankles into shoes. Make legs longer only if the full-body reference requires it; separate visual overlap from bone length.
5. Hands must have a wrist socket on the proximal side and a documented local orientation. Provide relaxed-down, open, fist, pointing, grip and palm poses. Do not use an up-facing palm as a neutral downward hand without rotation. Head expression sprites must not contain hands or props.
6. Use consistent pixel scale and transparent RGBA PNGs. Keep real painted overlap when cropping; remove unrelated pixels, halos and labels. Leave enough transparent canvas for rotation.
7. For every sprite record proximal/distal anatomical pivots (pixel coordinates), local forward direction, nominal bone length, overlap at both ends, draw order and optional joint mask. Use left/right-specific anchors, not identical guesses across mirrored assets.

## Rig composition
- Parent hierarchy: pelvis -> torso -> neck/head; torso -> shoulder -> upper arm -> forearm -> hand; pelvis -> thigh -> shin -> foot.
- Child proximal pivot must coincide with parent distal pivot in world space. Bone lengths are independent of the sprite bounding box and must not change as joints rotate.
- Compose back limbs, pelvis, torso, front limbs; place the neck behind the collar or use a collar overlay. Layer order can change for depth and turns. Use local rotations and foot IK for grounded walk cycles.
- Match shoulder and elbow silhouettes using dedicated bend sprites or deformable meshes where simple rotation fails.

## Acceptance checklist
- Neutral standing silhouette: natural proportions, no visible empty gap, no duplicate sleeves, no floating head or shoes.
- Shoulder sweep 0–90 degrees, elbow bend 0–120 degrees, knee bend 0–100 degrees, ankle flex ±20 degrees, head tilt ±20 degrees, wrist rotation ±45 degrees: inspect seams throughout. These are test targets, not universal anatomical limits.
- Front and three-quarter walk: contact, down, passing, up, opposite contact; no ground sliding, clipping or detached joints.
- Check seated pose and object grip; verify the hands attach by the wrist and the knees stay continuous.
- Inspect alpha, pivot alignment and silhouette at full resolution. Preserve previous versions and document failures.

Status: standard defined; revised art and runtime tests still pending. The existing PNGs and rig scripts remain unchanged.
