# neo-garden — project instructions

## Purpose and scope

neo-garden is a personal, distributed irrigation automation system. The target architecture is a Python web service on Raspberry Pi and one or more ESP32 field controllers. It provides a web UI and API for irrigation management. General home automation, surveillance and unrelated telemetry are outside the initial scope unless explicitly approved.

The repository begins as a Python scaffold, not a working irrigation system. Treat requirements and future components as planned, not implemented.

## Technical baseline

- Distribution: `neo-garden`; Python package: `neo_garden`.
- Use Python 3.13.x for the initial host baseline on macOS and Raspberry Pi OS 64-bit. Keep `.python-version`, `project.requires-python` and `uv.lock` consistent. Revisit the supported range after compatibility testing.
- Use uv for dependency management, environment synchronization and package builds. Use the project `.venv`; commit `uv.lock`, never edit it manually.
- Retain the `src/neo_garden/` layout and the `neo-garden` console entry point unless a change is approved. The original `src/main.py` is generated sample code, not an application requirement.
- The intended engineering baseline is pytest, pytest-cov, Ruff (lint and format), and mypy (strict for new production Python code). Do not assume that these tools are installed before bootstrap is complete.
- ESP32 firmware is a separate runtime and toolchain; the host Python version does not define the firmware language or framework.
- Do not select a web framework, database, transport protocol, firmware toolchain or deployment method without an approved architecture decision.

## Planned architecture boundaries

- The Raspberry Pi host owns user-facing configuration, scheduling, orchestration, status aggregation and the web API/UI.
- ESP32 controllers own device I/O and local safety enforcement; they must not rely on the host or internet for safety.
- Keep irrigation domain decisions independent of UI, network, persistence and hardware-specific APIs. Integrate external components through explicit interfaces and test doubles.
- Prefer one deployable host service initially; introduce separate services only when requirements justify them.
- Keep host code and documentation in one public GitHub repository. Introduce a separate firmware directory and shared protocol documentation once their designs are approved.

## Irrigation safety and reliability

- Normal development, automated tests and CI use simulated devices by default. Physical controllers, actual valves/pumps and live deployments require explicit operator approval.
- Do not send commands to a real controller or discover/contact live devices as part of development or testing without approval.
- Define and document safe actuator states, startup/shutdown, communication loss, power recovery, maximum active duration, conflicting operations and manual override before implementing live actuation.
- Require controller-local limits and safeguards; internet and host outages must not defeat these safeguards.
- Distinguish requested, acknowledged and observed device state. Do not present an acknowledgement as proof of physical valve position without feedback.
- Design commands with explicit timeouts, identifiers, bounded retries and duplicate handling. Document recovery and reconciliation behavior; do not replay stale start commands blindly after a restart.
- Preserve offline operation over the local network; external services must not be required for essential irrigation operation.
- Do not introduce assumptions about pressure or flow sensors, relay polarity, wiring, valve type or pin assignments. Verify hardware specifications and approved safety requirements before integration.

## Testing and validation

- Default tests must be deterministic, isolated and free from live hardware/network dependencies. Use controlled clocks, simulators and fixtures where needed.
- Separate unit tests from integration and future hardware-in-the-loop tests. Create additional test groups only when needed.
- Use JetBrains MCP inspections and semantic tools where available; they supplement, not replace, executable checks.
- After the tooling bootstrap, run these relevant checks from the project root:
  - `uv lock --check`
  - `uv sync --locked`
  - `uv run --locked ruff check .`
  - `uv run --locked ruff format --check .`
  - `uv run --locked mypy src`
  - `uv run --locked pytest --cov=neo_garden --cov-report=term-missing`
  - `uv build`
- Pin GitHub Actions to verified full commit SHAs. Keep CI read-only and independent of repository secrets and physical devices.
- Do not claim tests or integrations passed unless actually executed. Record unavailable tools, skipped tests and unverified platform compatibility. Build and validate on the target platform before claiming Raspberry Pi compatibility.
- Do not enforce a numerical coverage gate without an approved risk-based target.

## Repository and documentation

- Use the public [neo-garden repository](https://github.com/VadimKovalchuk/neo-garden) as the source of truth. Review files and commit metadata for personal information before publication. Keep secrets, virtual environments, caches, build outputs and machine-specific IDE settings out of version control.
- Keep `README.md` current. Document requirements, architecture, safety behavior and protocol contracts in `docs/` as decisions are approved; use ADRs for significant decisions.
- Treat approved requirements and ADRs as authoritative for implementation. Flag inconsistencies rather than silently resolving them.
- No direct deployment, firmware flashing, remote push, destructive operation or production-device test without separate approval.
- Do not embed credentials, network addresses, device identifiers or personal installation details in committed files. Use configuration placeholders and environment-specific settings.
