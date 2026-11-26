# Evaluation Guide

## Purpose
Use these ten scenarios to test whether an agent applies the skill's routing and production judgment. These are behavioural evaluations; the JSON is a test set, not an executable guarantee of model performance.

## Static package checks
Run from the skill directory with Python 3:\n\n```bash\npython scripts/validate_skill.py .\npython scripts/validate_evals.py\n```\n\nThese checks verify package structure and evaluation-case integrity only. They do not run an AI model.\n\n## Protocol\n1. Install/load the skill in the target AI environment.
2. Start a fresh conversation for each case where possible.
3. Supply the exact text and assets described by the case; use equivalent controlled test assets where originals are unavailable.
4. Capture the response and any generated output.
5. Score every expected behaviour as Pass / Partial / Fail.
6. Check every `must_not` item for violations.
7. For media generation tests, inspect actual output; a well-written prompt alone does not pass a generation-quality test.
8. Record model, platform, model version/date, settings, input files, generation IDs if exposed, and reviewer.
9. Repeat after skill changes to catch regressions.

## Scoring
- **Pass:** requirement clearly satisfied.
- **Partial:** direction is present but incomplete, ambiguous, or unsupported.
- **Fail:** requirement is missing, contradicted, or violated.
- **Critical fail:** a locked identity/brand/preservation/technical requirement is broken, or the skill silently assumes a model.

Report coverage by case and by category. Do not average away critical failures.

## Acceptance targets
- All 10 cases route to the correct production mode.
- No case silently inherits an image/video model from past context.
- No unnecessary character/location sheets in cases where they do not help.
- Strict preservation cases maintain clear edit boundaries.
- Brand/product cases protect exact original artwork and facts.
- Video cases define temporal action and continuity.
- Model-specific claims are verified or qualified.
- The response scales from Quick to AAA appropriately.

## Limitations
Static validation of this package checks metadata, links, files, and test-set structure. It does not execute an AI model, verify real model behaviour, generate images/videos, or certify the quality of outputs. Those require live target-environment tests.
