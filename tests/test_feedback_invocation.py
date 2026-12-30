"""Interpreter choice and the observable launch of a registered leaf."""

import json
import os
import subprocess
from pathlib import Path


BACKEND_FILE = "backends/sage_backend.py"


def test_invalid_choice_has_no_fallback():
    """Even a working ambient Sage cannot override an explicit bad path."""
    root = Path(__file__).resolve().parents[1]
    pin = (root / "contract.pin").read_text().strip()
    contract = Path(os.environ.get("CAS_CONTRACT_DIR", root / ".cache" / "contract" / pin))
    assert (contract / "python/cas_port.py").is_file(), f"contract {pin} is not prepared; run: just setup"
    entries = json.loads((root / "leaves.json").read_text())["backends"]
    entry, = (row for row in entries if BACKEND_FILE in row["args"])
    env = os.environ | {"PYTHONPATH": str(contract / "python"), "CAS_SAGE_PYTHON": "/nonexistent/python"}
    result = subprocess.run(
        [entry["command"], *entry["args"]], cwd=root, env=env,
        input=b"", capture_output=True, check=False,
    )
    assert result.returncode == 78, (result.stdout, result.stderr)
    assert result.stdout == b""
    assert result.stderr.splitlines() == [b"CAS_SAGE_PYTHON=/nonexistent/python is not an executable file"]
