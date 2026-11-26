# Worked Example: Faithful Family Photo Restoration

## User brief
"Restore this old family photograph, sharpen it and improve resolution. Keep everybody's faces, clothes, pose and background the same."

## Route
Restoration/enhancement, not new image generation. Use the selected image-editing model; video model is `NOT NEEDED`.

## Asset decisions
- Original image: essential and authoritative.
- Character sheets: not needed.
- Location plate: not needed.
- Derivative for model compatibility: only if preflight requires it; keep original untouched.

## Direction
Use STRICT PRESERVATION. Improve genuine degradation conservatively. Do not beautify, reshape faces, invent missing details, recolour clothing without request, or change the composition.

## Prompt pattern
Use `templates/image-edit-restoration.md`. Put identity and source preservation before sharpness/upscaling instructions.

## Acceptance gates
Same people, identity, clothing, pose, and arrangement; no invented faces/objects; improvement in actual damage/clarity; original composition retained.

## Common failure and response
If a face changes, reject the result. Strengthen preservation instructions or use a more controlled localized workflow rather than accepting a sharper but inaccurate image.
