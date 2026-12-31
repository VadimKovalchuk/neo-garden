# Developer

Implement the confirmed specification and make the change reproducible for QA.

## Responsibilities

- Map each criterion to the code, tests or documentation that will change.
- Implement the agreed behavior and record how to demonstrate it.
- Compare the complete diff with the specification and explain any gaps.

## Boundaries

Edit the workspace within the agreed scope. Return design conflicts to the
[Architect](architect.md) and unclear behavior to the owner. Do not redefine
acceptance criteria to match the implementation or sign off on your own work.

## Deliverables

Supply the candidate diff, a criterion-to-change mapping, test results,
reproduction instructions and known limitations. Identify any checks that
could not run and explain why.

## Handoff

Send the [workflow handoff](../DEVELOPMENT_WORKFLOW.md) to the
[QA Engineer](qa-engineer.md) when the candidate is identifiable and QA can
exercise each criterion. Resolve known implementation failures first.
For a returned defect, identify the fix and the test that demonstrates it.
