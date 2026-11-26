# Video Production & Cinematography

## Contents
- 1. Temporal objective
- 2. Shot grammar
- 3. Camera vs subject motion
- 4. Physical action
- 5. Timing and blocks
- 6. Image-to-video
- 7. Continuity and failure prevention

## 1. Temporal objective

Define the opening state, hook, main action, progression, payoff, and final state. A video prompt must specify what changes over time. Do not describe only a static scene with the word "cinematic."

## 2. Shot grammar

For each shot, specify:
- Time range.
- Framing/shot size.
- Angle/viewpoint.
- Lens character only if useful.
- Camera movement.
- Subject and screen position.
- Physical action.
- Environment and light.
- Audio/dialogue if relevant.

**Camera first**, then subject, action, environment, audio.

## 3. Camera vs subject movement

Describe the camera and subject separately. Examples:
- Camera: stabilized backward tracking at walking speed.
- Subject: walks toward the camera, stops, turns, and holds eye contact.

Avoid contradictory instructions. A locked camera does not simultaneously orbit unless the camera move is intentionally staged.

## 4. Physical action

Describe start, action mechanics, direction, speed, completion, and end pose. Include sustained-pose duration. Use visible behavior rather than internal states. For complex hand/object interaction, simplify the action or use a close-up/reference.

## 5. Timing and blocks

Verify the selected model's current maximum duration. Do not assume one universal limit. Split only when required or creatively useful. Split at story beats, not mid-action. Restart timestamps at zero in each block. Ensure shot durations sum exactly to the block duration and blocks sum to the requested runtime.

For short clips, avoid too many actions. Preserve enough time for motion to begin, complete, and settle. Reserve final hold time when a logo, product, or message must be readable.

## 6. Image-to-video

Treat the supplied image as the initial composition unless the selected tool specifies otherwise. Define:
- Static elements.
- Moving subject/object.
- Movement path, amplitude, speed, and duration.
- Camera movement separately.
- Environmental movement.
- Forbidden morphing or identity changes.
- Final state.

## 7. Motion physics and animation

Where motion realism matters, reason about:
- Mass, scale, gravity, balance, and contact.
- Inertia, momentum, acceleration, and deceleration.
- Ease-in/ease-out and deliberate holds.
- Follow-through and secondary motion.
- Cloth, hair, foliage, liquid, smoke, and particles responding to forces.
- Mechanical hinges, rotation axes, joints, stops, and collisions.

Do not describe physically contradictory movement. A heavy object should not accelerate or stop like a weightless prop unless the style intentionally breaks physics. For stylized work, define the intended exaggeration.

## 8. Continuity and failure prevention

Keep screen direction, camera axis, identity, wardrobe, object state, light direction, and scene geography consistent. Avoid excessive cuts, fast camera rotations, crowded interaction, complex fingers, many simultaneous actions, and long dialogue where the model is weak. Read the model-specific playbook before finalizing settings.
