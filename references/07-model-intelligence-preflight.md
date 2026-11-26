# Model Intelligence, Research & Media Preflight

## Contents
- 1. Model selection
- 2. Capability research
- 3. Media preflight
- 4. Compatibility repair
- 5. Budget and credit strategy
- 6. Tool truthfulness

## 1. Model selection

Require exact user choices or `NOT NEEDED` for image model, video model, and platform. If user asks for recommendation, compare task-fit, reference fidelity, text/logo handling, motion, audio, editing, limits, cost, access, and preferred ecosystem. Obtain selection before model-specific final instructions.

## 2. Capability research

When current capabilities matter, prioritize:
1. Official model documentation.
2. Official platform documentation/UI.
3. Release notes.
4. Reputable independent tests.
5. Community reports, clearly labelled as anecdotal.

Record the date and distinguish model-native capability from platform integration. Never hardcode volatile limits as permanent universal facts.

Check only relevant capabilities: reference image support, slot count, file formats, image/video/audio limits, dimensions, aspect ratios, duration, first/last frame, extend/edit modes, audio/lip-sync, frame rate, resolution, and pricing/credits.

## 3. Media preflight

Inspect actual files when accessible. For a repeatable local check, run `python scripts/inspect_media.py <path>`; provide `--min-aspect`, `--max-aspect`, or `--max-mb` only after confirming the selected platform's limits. The script reads metadata only and does not modify the source.

Inspect:
- File type/container and codec if applicable.
- Pixel dimensions and aspect ratio.
- File size.
- Alpha/transparency.
- Colour mode/profile when relevant.
- Image sharpness, crop, visible content.
- Video duration, frame rate, resolution, rotation/orientation.
- Audio duration, sample rate, channels, clipping when relevant.
- Whether critical subjects/details are visible.

Use tools only when available. Do not state that a check passed unless measured.

## 4. Compatibility repair

Create a derivative, preserve the original:
- Add canvas padding to change ratio without distortion.
- Crop only if user permits and key content remains.
- Resize proportionally.
- Convert file format.
- Flatten transparency only if required and with appropriate background.
- Extract representative frames for video review if tools support it.

Never stretch a logo, face, or product. After conversion, verify the derivative's dimensions, ratio, and size. Clearly label original vs prepared copy.

## 5. Budget and credit strategy

- Verify costs/credits from current platform UI or official source.
- Do not invent credit estimates.
- Preflight assets before expensive generation.
- Test the riskiest shot or asset first.
- Generate one representative draft before producing variations.
- Reuse approved assets.
- Change one major variable per retry.
- Reserve high-resolution/final generations for approved compositions.
- Track failed attempts and avoid repeating the same failure.

## 6. Tool truthfulness

Do not claim direct access to or control over a third-party account unless a connected tool actually provides it. If the user must perform the upload/generation, give precise instructions and wait for their result.
