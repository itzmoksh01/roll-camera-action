# Image Edit / Restoration Prompt Template

Replace every placeholder. This template is preservation-first; remove or adapt preserve rules that conflict with the user's requested changes.

```text
TASK: [FAITHFUL EDIT / RESTORATION / ENHANCEMENT / CONTROLLED TRANSFORMATION]
IMAGE MODEL: [USER-SELECTED MODEL]
PLATFORM: [USER-SELECTED PLATFORM]
SOURCE: [REFERENCE ID]
OUTPUT: [ASPECT RATIO / FORMAT / DIMENSIONS IF SUPPORTED]

EDIT, NOT REGENERATION:
[State whether the original image must remain the same photograph.]

PRESERVATION LEVEL:
[STRICT PRESERVATION / CONTROLLED EDIT / CREATIVE TRANSFORMATION]

PRESERVE:
[Identity, facial geometry, pose, clothing, objects, composition, background, lighting, perspective, and all unrelated content.]

CHANGE ONLY:
[Precise requested edit and affected region.]

RESTORE / ENHANCE:
[Noise, blur, compression, scratches, fading, colour, sharpness, resolution.]

INTEGRATION:
[Perspective, edge blending, lighting, shadows, texture, reflections.]

DO NOT:
[Unrequested edits, identity drift, hallucinated content, invented details.]

FINAL ACCEPTANCE:
[What must be visibly true in the result.]
```
