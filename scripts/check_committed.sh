#!/usr/bin/env bash
set -euo pipefail
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX
exec python3 - "$@" <<'PY'
"""Inspect one immutable revision. Never run a case from the author's checkout."""

import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from contextlib import suppress
from pathlib import Path


def stop(signum, frame):
    if signum == signal.SIGALRM:
        raise TimeoutError
    raise SystemExit(128 + signum)


def run(*args, capture=False, env=None):
    """Terminate the whole command on interruption, and preserve its native failure."""
    with subprocess.Popen(args, stdin=subprocess.DEVNULL, env=env, start_new_session=True,
                          stdout=subprocess.PIPE if capture else None, text=True) as process:
        try:
            output, _ = process.communicate()
        except BaseException:
            with suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGINT)
            try:
                process.wait(timeout=0.4)
            except subprocess.TimeoutExpired:
                with suppress(ProcessLookupError):
                    os.killpg(process.pid, signal.SIGKILL)
            raise
    if process.returncode:
        raise SystemExit(process.returncode)
    return output


def git(*args):
    return run("git", *args, capture=True).rstrip("\n")


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")


def selected(revision, base):
    parents = git("rev-list", "-1", "--parents", revision).split()[1:]
    previous = [base] if base else parents[:1]
    names = git("diff-tree", "--root", "--no-commit-id", "--no-renames", "-r", "-z",
                "--name-only", "--diff-filter=d", *previous, revision, "--", "backends", "leaves*.json")
    files = set()
    for name in filter(None, names.split("\0")):
        if name.startswith("backends/"):
            files.add(name)
        elif "/" not in name:
            for entry in json.loads(Path(name).read_text())["backends"]:
                files.update(arg for arg in [entry["command"], *entry["args"]] if arg.startswith("backends/"))
    cases = {}
    covered = set()
    for row in Path("tests/focus.tsv").read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        backend, case = row.split("\t")
        if backend in files:
            cases.setdefault(case, backend)
            covered.add(backend)
    return cases, files - covered


def unavailable(report):
    """Only the selected test's exception can excuse an optional engine."""
    if not report.is_file() or os.getenv("CAS_REQUIRE_ENGINE") == "1":
        return None
    results = ET.parse(report).findall(".//testcase")
    if len(results) != 1 or results[0].find("error") is not None:
        return None
    failure = results[0].find("failure")
    if failure is not None:
        return re.match(r"(?:[\w.]+\.)?EngineUnavailable: (.+)", failure.get("message", ""))


def check(root, work):
    global step
    revision = commit(sys.argv[1])
    base = commit(sys.argv[2]) if len(sys.argv) == 3 else None
    short = git("rev-parse", "--short", revision)
    print(f"checking {short}", flush=True)
    run("git", "worktree", "add", "--quiet", "--detach", str(work), revision)
    os.chdir(work)
    step = "prepared contract"
    pin = Path("contract.pin").read_text().strip()
    if not re.fullmatch("[0-9a-f]{40}", pin):
        raise SystemExit("contract.pin must name one full Git revision")
    cached = Path(".cache/contract") / pin
    prepared = Path(os.environ.pop("CAS_CONTRACT_DIR", root / cached))
    if not prepared.is_absolute():
        prepared = root / prepared
    if not (prepared / "python/cas_port.py").is_file():
        raise SystemExit(f"contract {pin} is not prepared")
    shutil.copytree(prepared, cached, symlinks=True)
    ports = Path(".cache/declared-ports")
    ports.mkdir()
    shutil.copyfile(cached / "api/declared-ports.json", ports / f"{pin}.json")
    step = "test"
    run("just", "test")
    step = "case selection"
    cases, uncovered = selected(revision, base)
    passed = missing = 0
    for name in sorted(uncovered):
        print(f"No result: no case for {name} in tests/focus.tsv")
        missing += 1
    for number, (case, backend) in enumerate(cases.items()):
        step = case
        print(f"{backend} {case}", flush=True)
        report = work.parent / f"case-{number}.xml"
        # The focused runner owns a separate process group. Give it time to reap it.
        remaining = deadline - time.monotonic() - 1
        if remaining <= 0:
            raise TimeoutError
        env = os.environ | {"CAS_TEST_TIMEOUT": f"{remaining:.6f}", "AI_REVIEW_CI_JUNIT_REPORT": str(report)}
        try:
            run("just", "test-file", backend, case, env=env)
        except SystemExit as error:
            if error.code == 124:
                raise TimeoutError from error
            problem = unavailable(report) if error.code == 1 else None
            if problem is None:
                raise
            print(f"No result: {case} needs an engine ({problem[1]})")
            missing += 1
        else:
            passed += 1
    if base:
        step = "conformance"
        # A container launcher may see the same temporary tree under a host prefix.
        if source := os.getenv("CAS_DOCKER_SOURCE"):
            parent = next(p for p in work.parents if p.samefile(source))
            os.environ["CAS_DOCKER_SOURCE"] = str(Path(source) / work.relative_to(parent))
        run("just", "conformance")
    print(f"checked {short}: {passed} cases passed, {missing} without result")


if len(sys.argv) not in (2, 3):
    raise SystemExit("usage: scripts/check_committed.sh COMMIT [BASE]")
root = Path.cwd()
step = "checkout"
for sig in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM, signal.SIGALRM):
    signal.signal(sig, stop)
with tempfile.TemporaryDirectory(prefix="leaf-check-") as temp:
    work = Path(temp).resolve() / "candidate"
    deadline = time.monotonic() + 60
    signal.alarm(60)
    try:
        check(root, work)
    except TimeoutError:
        print(f"No result: {step} (60 s of 60 s)")
    finally:
        signal.alarm(0)
        os.chdir(root)
        if (work / ".git").exists():
            subprocess.run(["git", "worktree", "remove", "--force", str(work)], check=True)
PY
