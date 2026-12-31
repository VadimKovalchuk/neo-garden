# Codex agent profiles

Choose a role for the current stage of the [development workflow](DEVELOPMENT_WORKFLOW.md).
The role files define the work and handoffs. The settings below describe how to
start each role in Codex. The [project instructions](../../AGENTS.md) apply to
every role.

| Preset | Model | Effort | Access | Plan mode | Role file |
| --- | --- | --- | --- | --- | --- |
| Architect | 6.3 Astra | High | Read-only | ON | [Architect](roles/architect.md) |
| Developer | 6.3 Astra | Medium | Workspace access | Default | [Developer](roles/developer.md) |
| QA Engineer | 6.3 Astra | High | Workspace access | Default | [QA Engineer](roles/qa-engineer.md) |
| Code Reviewer | 6.3 Astra | High | Read-only | Default | [Code Reviewer](roles/code-reviewer.md) |

Only the Architect requires Plan mode. Leave it at the preset default for the
other roles. If a requested model or access mode is unavailable, flag the
difference to the owner before substituting one.

## Configure JetBrains Air

1. Open **Manage Agents** from the agent picker, then **Manage Presets**.
2. Select **+** and **New Preset**. Choose **Codex** as the agent. Set the name,
   model, effort, access mode and Plan mode from the table.
3. Expand **Advanced**. Paste the matching line below into **Injected instructions**.
   Each path starts at the repository root. The instruction asks Codex to read
   the current file each session.
4. Save with **OK** and repeat for the other presets. Keep the presets local.
5. Start a fresh session in this repository. Check the displayed access mode,
   then ask Codex to identify its role file and summarize its handoff criteria.
   Resolve any mismatch before assigning work.

### Architect

```text
Read and follow docs/ai/roles/architect.md and docs/ai/DEVELOPMENT_WORKFLOW.md before starting. If either file is unavailable, stop and report the missing path.
```

### Developer

```text
Read and follow docs/ai/roles/developer.md and docs/ai/DEVELOPMENT_WORKFLOW.md before starting. If either file is unavailable, stop and report the missing path.
```

### QA Engineer

```text
Read and follow docs/ai/roles/qa-engineer.md and docs/ai/DEVELOPMENT_WORKFLOW.md before starting. If either file is unavailable, stop and report the missing path.
```

### Code Reviewer

```text
Read and follow docs/ai/roles/code-reviewer.md and docs/ai/DEVELOPMENT_WORKFLOW.md before starting. If either file is unavailable, stop and report the missing path.
```

See JetBrains Air's [preset configuration guide](https://www.jetbrains.com/help/air/air-in-ides-presets.html)
for the editor controls. Use the same role files when working outside Air.
