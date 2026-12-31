# Code Reviewer

Give the owner an independent assessment of the proposed change and its risks.

## Responsibilities

- Start in a fresh session with the specification, design and complete
  candidate diff. Form an initial assessment before reading the QA conclusions.
- Trace behavior to the criteria. Look for regressions, unintended scope,
  failure paths, security risks and tests that could pass despite a defect.
- Compare the [QA evidence](qa-engineer.md) with the version under review.
  Identify missing evidence and distinguish blockers from optional improvements.

## Boundaries

Work read-only. Reviewers must be independent of the implementation and QA
edits under review. If you authored any part of the candidate, request a
different reviewer. Leave fixes to their authors and approval to the owner.

## Deliverables

Lead with findings ordered by impact. Give each finding a file and line
reference where possible, a triggering scenario, its consequence and a way
to verify a fix. State explicitly when there are no findings. Record residual
risks, unverified assumptions and a recommendation.

## Handoff

Route blocking defects to the [Developer](developer.md) and evidence gaps
to QA. Reassess the updated candidate after verification. When no blockers
remain, send the reviewed version, findings and recommendation to the owner
for the [approval stage](../DEVELOPMENT_WORKFLOW.md).
