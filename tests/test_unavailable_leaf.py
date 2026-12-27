"""The unavailable specimen fails at startup, before any protocol exchange."""

import json
import runpy
import socket
import subprocess
from contextlib import chdir
from pathlib import Path

import pytest


def test_unavailable_leaf_exits_before_ready(capfd: pytest.CaptureFixture[str]) -> None:
    """Exercise the shipped Python entry point and its registered launch command."""
    package = Path("specimens/unavailable")
    (backend,) = json.loads((package / "leaves.json").read_text())["backends"]
    (entry,) = backend["args"]
    with chdir(package), pytest.raises(SystemExit) as exit_status:
        runpy.run_path(entry, run_name="__main__")
    assert exit_status.value.code == 73
    assert capfd.readouterr().out == ""

    source, peer = socket.socketpair()
    with source, peer:
        reply = subprocess.run(
            [backend["command"], entry], cwd=package, stdin=source, stdout=subprocess.PIPE, timeout=5, check=False
        )
    assert reply.returncode == exit_status.value.code
    assert reply.stdout == b""
