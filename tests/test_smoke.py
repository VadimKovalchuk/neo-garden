import subprocess
import sysconfig
from importlib.metadata import distribution
from pathlib import Path

from neo_garden import main


def test_console_registration() -> None:
    scripts = distribution("neo-garden").entry_points.select(group="console_scripts")
    assert scripts["neo-garden"].load() is main


def test_console_entry_point() -> None:
    command = Path(sysconfig.get_path("scripts")) / "neo-garden"
    result = subprocess.run([command], capture_output=True, text=True, timeout=5, check=False)

    assert result.returncode == 0, result.stderr
    assert result.stdout == "Hello from neo-garden!\n"
    assert result.stderr == ""
