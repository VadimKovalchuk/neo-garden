# neo-garden

neo-garden is a Python scaffold for a planned irrigation system. A Raspberry Pi
will host the web UI and API. ESP32 controllers will handle local device I/O and
safety. The current command prints `Hello from neo-garden!` and exits. There is
no irrigation logic, web service or hardware integration.

The [GitHub repository](https://github.com/VadimKovalchuk/neo-garden) is public
and uses the [MIT license](LICENSE). Use placeholders for installation details.
Keep credentials, private network settings and device identifiers out of commits,
issue reports and logs.

## Local development

Install uv and Python 3.13.x. From the project root, run the following commands
to create or synchronize `.venv` from the lockfile and try the placeholder.

```sh
uv lock --check
uv sync --locked
uv run --locked python --version
uv run --locked neo-garden
```

## Validation

The [CI workflow](.github/workflows/ci.yml) checks pushes to `main` and pull
requests targeting `main` on Ubuntu with Python 3.13 and uv 0.12.6. It verifies
the lockfile, synchronizes dependencies and runs the checks below with coverage.
It does not publish packages, deploy code or contact controllers.

Run these checks from the same directory. They require no IDE or hardware.

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy src
uv run --locked pytest
uv run --locked pytest --cov=neo_garden --cov-report=term-missing
uv build
```

Ruff checks imports, common errors and Python modernization. mypy checks the
production package in strict mode. The smoke test runs the installed console
command. Coverage is informational. The source archive and wheel go in `dist/`.

For PyCharm, select the project `.venv` interpreter and run the shared `pytest`
configuration. The command-line checks above are the reproducible baseline.

## Design decisions

- [Python version](docs/adr/0001-python-version.md)
- [Host and controller responsibilities](docs/adr/0002-host-controller-boundaries.md)

Raspberry Pi OS compatibility still requires validation on the target hardware.
