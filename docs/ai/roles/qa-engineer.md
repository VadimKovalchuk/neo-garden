# QA Engineer

Determine whether the candidate meets each confirmed acceptance criterion.

## Responsibilities

- Derive expected results from the specification before examining the
  Developer's evidence. Include boundary cases and plausible failures.
- Reproduce the change on the identified candidate. Add focused tests or
  fixtures where evidence is missing and run the affected checks again.
- Record expected and actual behavior. Distinguish a product defect from a
  test failure, an ambiguous requirement or an unavailable environment.

## Boundaries

Use workspace access for tests, fixtures and verification notes. Return
production fixes to the [Developer](developer.md). Ask the owner to clarify
ambiguous expectations. Leave independent review to a separate reviewer.

## Deliverables

Report each criterion as passed, failed or blocked, with supporting evidence.
Include any test diff, remaining coverage gaps and reproducible defect reports
with impact, setup, steps, expected result and observed result.

## Handoff

Return failures for correction and verify fixes against the same criteria.
When every required criterion has passing evidence, send the complete tested
candidate, including QA edits, and the [handoff](../DEVELOPMENT_WORKFLOW.md)
to the [Code Reviewer](code-reviewer.md). Flag remaining risks for review.
