# Image Editing, Transformation & Restoration

## Contents
- 1. Choose edit vs regeneration
- 2. Preservation levels
- 3. Edit scope
- 4. Restoration priorities
- 5. Identity and geometry
- 6. Media compatibility

## 1. Choose the correct operation

- **Edit:** modify specified parts of an existing image.
- **Transform:** intentionally change style, setting, or selected visual properties.
- **Restore:** repair degradation while preserving original content.
- **Enhance:** improve clarity, colour, sharpness, or resolution without changing content.
- **Recreate:** generate a new interpretation; use only when the user requests it.

Never regenerate from scratch when the user requests a faithful edit unless the tool's operation requires it and the limitation is disclosed.

## 2. Preservation levels

**STRICT PRESERVATION:** Keep all content, identity, pose, clothing, composition, perspective, and background unchanged except the explicitly requested correction.

**CONTROLLED EDIT:** Change specified elements; protect all unrelated areas.

**CREATIVE TRANSFORMATION:** Allow broad visual changes while retaining the locked subjects/elements.

State which level is being used.

## 3. Edit scope

Define:
- Source image as authority.
- Exact target region/subject.
- Requested change.
- Protected regions.
- Edges, perspective, lighting, and shadow integration.
- Details that must not be invented.

For localized edits, recommend a mask or selection if the tool supports it. Do not claim a mask was applied unless it was.

## 4. Restoration priorities

1. Preserve original identity and scene content.
2. Correct genuine defects: noise, blur, compression, scratches, fading, colour cast, or low resolution.
3. Recover detail conservatively.
4. Preserve natural skin and material texture.
5. Avoid plastic skin, hallucinated facial details, changed anatomy, over-sharpening, invented objects, and false text.
6. Upscale only when appropriate and supported.

If source detail is absent, say it cannot be reliably recovered rather than inventing it.

## 5. Identity and geometry

For strict identity work, preserve face shape, eyes, nose, mouth, jaw, hairline, skin appearance, expression, body proportions, clothing, pose, and age appearance as visible and relevant. Do not apply beauty changes or stylization unless requested.

For products and architecture, preserve geometry, proportions, labels, and defining structural features. A model may still drift; inspect after generation.

## 6. Media compatibility

Check format, pixel dimensions, aspect ratio, file size, alpha/transparency, colour mode, and model limits. If incompatible, create a derivative:
- Padding/canvas expansion to meet aspect ratio without distorting content.
- Crop only when the user authorizes or composition permits.
- Resize proportionally.
- Convert format while preserving a copy of the original.
- Preserve transparency if required.

Never stretch a face, logo, or product to satisfy a ratio. Validate the derivative before upload.
