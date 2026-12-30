# ADR 0001 — Python 3.13 for the host

Accepted for the initial host scaffold.

The development machine runs macOS. The planned host runs 64-bit Raspberry Pi OS.
Keeping both on one Python minor release limits differences during early development.

Use Python 3.13.x. Pin 3.13 in `.python-version` and require `>=3.13,<3.14` in
`pyproject.toml`. Use uv to generate `uv.lock`, synchronize the project environment
and build packages with uv_build. The lockfile fixes package versions while allowing
Python patch updates within 3.13.

Revisit the range after testing on the target platform. This decision applies only
to the host service. The ESP32 toolchain remains open.
