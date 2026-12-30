"""Pytest access to the same registered processes as conformance."""

import json
import os
import subprocess

import pytest
from leaf_process import ROOT, LeafProcess


def start_leaf(entry, environment):
    """Start a single command with the caller's environment and ordered arguments."""
    return LeafProcess(entry, environment)


@pytest.fixture
def registered(request):
    """Resolve one selected backend, allowing identical entries in several manifests."""
    selected = os.environ.get("CAS_LEAF_BACKEND_FILE") or request.module.BACKEND_FILE
    backend = "backends/sage_backend.py" if selected in {"backends/wire.py", "backends/engine_python.py"} else selected
    entries = {}
    for manifest in sorted(ROOT.glob("leaves*.json")):
        for entry in json.loads(manifest.read_text())["backends"]:
            if backend in entry["args"]:
                entries[entry["command"], *entry["args"]] = entry
    if len(entries) != 1:
        pytest.fail(f"{selected}: expected one manifest invocation, found {len(entries)}")
    return next(iter(entries.values()))


@pytest.fixture
def report_leaf(pytestconfig):
    """Keep the launch, engine and revision visible on successful runs."""
    reporter = pytestconfig.pluginmanager.getplugin("terminalreporter")

    def report(process):
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

        head = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", "HEAD"],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        if head.returncode not in (0, 1):
            pytest.fail(head.stderr)
        version = head.stdout.strip() or "unborn"
        if git("status", "--porcelain"):
            version += " modified"
        selected = os.environ.get("CAS_LEAF_BACKEND_FILE") or process.argv[-1]
        reporter.write_line(f"{selected} {process.argv!r} pid={process.pid} {process.backend} {process.backend_version} {version}")

    return report


@pytest.fixture
def leaf(registered, report_leaf):
    """Use one process for all the requests in the test."""
    with start_leaf(registered, os.environ) as process:
        report_leaf(process)
        yield process
