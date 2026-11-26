# Contributing

Thanks for helping improve Roll Camera Action.

## What is valuable

- Reproducible examples showing a real improvement.
- New routing or evaluation cases for overlooked visual tasks.
- Model-specific guidance backed by current official documentation or repeatable tests.
- Improvements to preservation, identity, product, brand, and continuity workflows.
- Fixes to installation, packaging, or validation scripts.

## Before opening an issue

1. Search existing issues.
2. Include the project version and relevant file.
3. Describe expected versus actual behaviour.
4. Include the smallest reproducible example.
5. Do not upload private photos, client assets, credentials, or copyrighted material without permission.

## Pull request workflow

1. Create a focused branch.
2. Make one coherent change per PR.
3. Update relevant references/templates/examples.
4. Add or update evaluation cases when behaviour changes.
5. Run:

   ```bash
   python scripts/validate_skill.py .
   python scripts/validate_evals.py
   python -m unittest discover -s tests -v
   ```

6. Explain the reason for the change, compatibility impact, and evidence.

## Model-specific guidance

State:
- Model and platform.
- Date checked.
- Official documentation or reproducible source.
- Confirmed behaviour versus anecdotal observations.
- Any version or regional limitations.

Do not hardcode volatile model limits as timeless facts.

## Scope and quality

Keep the main `SKILL.md` concise. Put specialist details in the relevant `references/` file and link them from the skill entrypoint. Do not add complexity without showing how it improves a real task.
