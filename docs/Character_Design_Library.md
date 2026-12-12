# Mind in Motion — Character Design Library v1
Reusable original procedural design resources; not finished videos. Read alongside Trial_Visual_Matrix.csv and the approved production scripts. These supplemental rules override old defaults for character layout and visuals; approved topics, titles, objectives, music rotation and schedule stay unchanged.

## Families
- classic_stick: simple monoline figure; quick readable motion.
- tall_slim: elongated torso and limbs, good for broad gestures.
- short_round: compact rounded silhouette, expressive weight shifts.
- broad_stocky: broad torso, thick limbs, readable physical interaction.
- big_head: oversized head, small torso, close-up facial acting.
- geometric: squared head and graphic torso, abstract/metaphor scenes.
- expressive_cartoon: rounded head, visible eyes and expressive poses.
- minimal_silhouette: simplified dark or brightly outlined shape for graphic scenes.
- humanlike: moderate proportions, articulated limbs, humanlike staging.

Body shape is not a personality label. Rotate roles and colors across silhouettes. For same-person comparisons, use the same character base across panels. Keep character identity consistent inside each episode. Use clear saturated colors, readable outlines, and quiet contrasting backgrounds. Check phone-scale and grayscale readability.

## How to use
`character_rig.py` implements a basic reusable Pillow renderer with parameterized body proportions, arm and leg joints, lean, head tilt, gaze, blink and mouth expression. It returns joint positions. The scene animator must implement timing, interpolation, foot-contact correction, actual camera motion, and effect compositing; this is not a finished physics engine. The sample contact sheet is an actual test render of the rig. The matrix is a proposed design direction, not a pre-rendered video commitment. At runtime validate story fit and revise if needed without changing approved titles or objectives.

## Daily workflow
Choose three visually distinct directions, plan poses, scenes, text color and effect timing; use only the existing eight downloaded music tracks. Render episode-specific animation, inspect representative frames and transitions, compare with recent episodes, and record character family, proportions, hook, layout, color palette, background, effect cues, QC results and comparable audience metrics. Hold if audio, rendering or publishing fails. No new music downloads or paid generation.
