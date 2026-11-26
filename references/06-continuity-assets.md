# Continuity, References & Asset Management

## Contents
- 1. Reference authority
- 2. Reference IDs
- 3. Character, product, location
- 4. Continuity bible
- 5. Asset ledger
- 6. Project state record

## 1. Reference authority

For each reference record:
- Source and whether original or derivative.
- Authority level.
- Purpose.
- What it controls.
- What it must not override.
- Essential/useful/optional status.
- Known uncertainty.

Do not allow an aesthetic reference to overwrite a factual identity or brand reference.

## 2. Stable reference IDs

Assign IDs only when the chosen model/interface uses them. Example:
- `@image1`: original logo.
- `@image2`: character identity.
- `@image3`: location photo.
- `@image4`: approved keyframe.

Keep order stable across generations. If slot capacity is limited, prioritize the authoritative source. Never invent special syntax unsupported by the platform.

## 3. Character, product, and location references

**Character:** portrait, neutral front view, side/rear view, wardrobe, distinguishing visible traits. Use one authoritative face source where possible.

**Product:** multiple views only when needed; exact geometry, labels, packaging, material, controls, ports, and scale.

**Location:** original site photograph controls actual architecture. A location plate controls framing/style only. Do not invent unseen architecture.

## 4. Continuity bible

Track only relevant categories:

| Area | Locked facts |
|---|---|
| Character | Identity, hair, face, clothing, body, handedness |
| Props | Object identity, quantity, hand, state, placement |
| Location | Spatial layout, landmarks, architecture |
| Lighting | Direction, quality, colour, time |
| Camera | Axis, screen direction, lens/framing, move |
| Product/brand | Geometry, exact artwork, colours, labels |
| Timeline | Shot order, previous end state, next start state |
| Audio | Voice, ambience, music, transition carryover |

State left/right facts in every relevant block if mirroring is a likely failure.

## 5. Asset ledger

Use a compact ledger:

| ID | Asset | Source | Purpose | Status |
|---|---|---|---|---|
| A01 | Original logo | User upload | Brand truth | Approved |
| A02 | Location plate | Derived | Composition | Draft |

Status values: Needed, Awaiting Source, Prepared, Approved, Rejected, Superseded, Final.

## 6. Project state record

For ongoing projects record:
- Project/version.
- Selected models/platform.
- Approved concept and locked requirements.
- Style DNA.
- Reference map and asset status.
- Continuity facts.
- Prompt version.
- Generation ID/seed if exposed.
- Known defects and next action.

Do not claim an ID/seed exists if the tool does not expose it.
