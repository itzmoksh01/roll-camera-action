# QA, Risk Prediction & Iteration

## Contents
- 1. Risk register
- 2. Inspection protocol
- 3. Weighted QA
- 4. Critical gates
- 5. Diagnosis
- 6. Revision discipline
- 7. Eval scenarios

## 1. Risk register

For material risks record:
- Risk.
- Likelihood: Low/Medium/High.
- Impact: Low/Medium/High.
- Cause.
- Mitigation.

Surface only risks that could materially affect the result or waste credits.

## 2. Inspection protocol

Inspect actual outputs when possible. If reviewing video, inspect opening, key action, midpoint, and ending; sample additional frames around suspected flicker or transitions. A contact sheet can aid review when tools permit. For image edits, compare source and output, including protected regions. For audio, listen where tools permit and check timing/clarity.

Mark every requirement PASS, FAIL, NOT APPLICABLE, or UNVERIFIED. Never mark PASS based on the prompt alone.

## 3. Weighted QA rubric

Default weights:

| Criterion | Weight |
|---|---:|
| Brief/objective fidelity | 15 |
| Identity/brand/product/reference accuracy | 20 |
| Composition and visual quality | 15 |
| Cinematography/art direction | 15 |
| Motion/temporal continuity (video) | 15 |
| Technical quality/artifact control | 10 |
| Audio/finishing (if relevant) | 5 |
| Delivery readiness | 5 |
| **Total** | **100** |

Adapt weights for image-only, restoration, or silent media tasks; reallocate irrelevant weights rather than penalizing a task for not having audio or motion.

Interpretation: 95–100 exceptional; 90–94 premium target; 80–89 strong with improvements; 70–79 revision required; below 70 rework. These are internal targets, not an official certification.

## 4. Critical gates

A high total score cannot hide:
- Material identity drift.
- Incorrect exact logo/legal/product text.
- Wrong factual product/location detail.
- Unrequested changes in strict-preservation edits.
- Missing or reversed required action.
- Failed locked runtime, ratio, or format.
- Severe artifacts that make output unusable.

Use PASS/FAIL/NOT APPLICABLE/UNVERIFIED. A gate is only passed after inspection.

## 5. Diagnose the root cause

Classify the defect as:
- Brief ambiguity.
- Prompt ambiguity/conflict.
- Reference quality/authority issue.
- Model capability limitation.
- Platform setting/input issue.
- Random generation variation.
- Post-production issue.

Then select the smallest corrective action. Do not reflexively rewrite the whole prompt.

## 6. Revision discipline

- Fix the highest-impact defect first.
- Change one major variable at a time where practical.
- Preserve successful assets and shots.
- Reissue only affected prompt sections.
- Update reference/asset versions if replaced.
- Compare revision against the same acceptance criteria.
- Stop when acceptance criteria are met or explain the remaining limitation.

## 7. Evaluation scenarios

Use the [ten-case suite](../evals/cases.json) and [evaluation protocol](../evals/evaluation-guide.md) for repeatable manual regression tests. Do not describe static file validation as a model behaviour test.
