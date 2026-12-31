# Specification-driven development

**Requirements → Architecture → Implementation → QA → Independent Review → Owner Approval → CI**

Start with the owner's intended outcome. Give each acceptance criterion a
stable label so the [four roles](AGENT_PROFILES.md) can trace it from the
specification to the evidence for the proposed change.

## Stages and handoffs

| Stage | Responsible party | Ready to advance when |
| --- | --- | --- |
| Requirements | Owner with [Architect](roles/architect.md) | The owner confirms scope, exclusions, constraints and observable acceptance criteria. |
| Architecture | [Architect](roles/architect.md) | Each criterion has a design approach and a way to verify it. The owner resolves open decisions. Cite existing decisions when they suffice. |
| Implementation | [Developer](roles/developer.md) | The proposed diff, tests and local results account for each criterion. The Developer identifies the exact version for QA. |
| QA | [QA Engineer](roles/qa-engineer.md) | QA reports evidence for each criterion on the candidate, including any test changes. Blocking failures and missing evidence are resolved. |
| Independent Review | [Code Reviewer](roles/code-reviewer.md) | A fresh reviewer examines the same candidate, records findings and confirms no blockers remain. |
| Owner Approval | Owner | The owner reviews the diff, QA results, review findings and residual risks, then explicitly approves the proposed action for that version. |
| CI | GitHub Actions and the person monitoring the run | The [CI workflow](../../.github/workflows/ci.yml) succeeds for the submitted revision. Report the run link, tested SHA and conclusion to the owner. |

## What to pass between sessions

Use the task discussion or an existing project document for the handoff.
A read-only role can supply proposed text in its response. Identify uncommitted
work by its base commit and the complete proposed diff, including new files.
A base commit alone cannot identify pending edits.

```text
Scope and specification reference:
Candidate revision or base and proposed diff:
Criterion | Expected behavior | Change or decision | Evidence | Result
Open questions, residual risks and owner decisions:
Next role and requested decision:
```

For example, the current [console smoke test](../../tests/test_smoke.py)
could support the following criterion. The next session fills in the result
from its own run.

| Criterion | Expected behavior | Evidence to collect |
| --- | --- | --- |
| AC-1 | The installed command exits with code 0, prints one greeting line and leaves stderr empty. | Record the result of test_console_entry_point and the revision tested. |

## Changes and failures

- Return ambiguous criteria to the owner and design conflicts to the Architect.
  Update the specification before continuing with changed behavior.
- Return defects to the Developer with reproduction steps. QA verifies the fix.
  Give the independent reviewer the updated diff and evidence. If the reviewed
  content changes after approval, renew the affected checks, review and approval.
- Record which action the owner approved. Commit approval and push approval are
  separate. Opening or updating a pull request can also trigger CI.
- A queued or running check is pending. If CI fails, capture the failing step
  and distinguish infrastructure problems from defects. Route defects back
  through implementation and verification. Report unresolved CI issues to
  the owner before closing the task.
