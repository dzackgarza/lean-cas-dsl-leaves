"""Check the private Git gates against disagreeing copies of the real backend."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest
from leaf_process import ROOT, contract_root

BACKEND = "backends/sage_backend.py"
CASE = "tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection"


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Create one local commit with the current gates and the prepared binding."""
    for name in subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).split():
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("CAS_REQUIRE_ENGINE", "1")
    contract = contract_root()
    monkeypatch.delenv("CAS_CONTRACT_DIR", raising=False)
    for name in subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0"):
        if name:
            path = tmp_path / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, path)
    cache = tmp_path / ".cache"
    shutil.copytree(contract, cache / "contract" / contract.name)
    (cache / "declared-ports").mkdir()
    shutil.copyfile(contract / "api/declared-ports.json", cache / "declared-ports" / f"{contract.name}.json")
    monkeypatch.chdir(tmp_path)
    git("init", "-q", "-b", "main")
    git("config", "user.name", "Gate fixture")
    git("config", "user.email", "fixture@example.org")
    git("add", "-A")
    base = git("commit-tree", git("write-tree"), "-m", "Fixture")
    git("update-ref", "refs/heads/main", base)
    git("update-ref", "refs/remotes/origin/main", base)
    source = Path(BACKEND).read_text()
    conversion = "finite_cardinal(int(size))"
    assert source.count(conversion) == 1
    return source, source.replace(conversion, "finite_cardinal(int(size) + 1)")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def snapshot():
    return git("symbolic-ref", "HEAD"), git("rev-parse", "HEAD"), git("write-tree"), Path(BACKEND).read_bytes()


def check_gate(refs=None):
    """Deliver the inputs Git gives the gate and check that its inspection is read-only."""
    before = snapshot()
    recipe = "test-commit" if refs is None else "test-push"
    result = subprocess.run(
        ["just", recipe],
        input=refs or "",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        env=os.environ | {"GIT_INDEX_FILE": str(Path(".git/index").resolve())},
    )
    assert snapshot() == before
    assert git("worktree", "list", "--porcelain").count("worktree ") == 1
    return result


def stage_broken(project):
    correct, broken = project
    Path(BACKEND).write_text(broken)
    git("add", BACKEND)
    Path(BACKEND).write_text(correct)
    result = check_gate()
    assert result.returncode != 0, result.stdout
    assert CASE in result.stdout, result.stdout
    assert "meth.cardinality obj.sets.fin(3) expected" in result.stdout, result.stdout
    assert "'args': [3]" in result.stdout and "'args': [4]" in result.stdout, result.stdout


@pytest.mark.sage_boundary
def test_staged_broken_binding_is_selected(project):
    """The unstaged repair cannot make the wrong three-point answer pass."""
    stage_broken(project)


@pytest.mark.sage_boundary
def test_index_is_the_test_input(project):
    """Change the index independently of both the working tree and the outgoing commit."""
    stage_broken(project)
    base = git("rev-parse", "HEAD")
    bad = git("commit-tree", git("write-tree"), "-p", base, "-m", "Broken candidate")
    correct, broken = project
    Path(BACKEND).write_text(correct + "\n# Correct staged conversion.\n")
    git("add", BACKEND)
    Path(BACKEND).write_text(broken)
    result = check_gate()
    assert result.returncode == 0 and "1 cases passed, 0 without result" in result.stdout, result.stdout
    Path(BACKEND).write_text(correct)
    result = check_gate(f"refs/heads/next {bad} refs/heads/main {base}\n")
    assert result.returncode != 0 and git("rev-parse", "--short", bad) in result.stdout, result.stdout
    assert CASE in result.stdout and "meth.cardinality obj.sets.fin(3) expected" in result.stdout, result.stdout


def test_hook_selectors_are_accepted(project):
    """The shared push check names a changed test file and at most one of its cases."""
    test = "tests/test_unavailable_leaf.py"
    case = "test_unavailable_leaf_exits_before_ready"

    def run(*selector):
        return subprocess.run(
            ["just", "test-file", *selector],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )

    for selector in ((test,), (test, case)):
        accepted = run(*selector)
        assert accepted.returncode == 0 and "1 passed" in accepted.stdout, accepted.stdout
    for selector in (("tests/no_such_file.py",), ("tests/../" + test,), (test, "test_*"), (test, BACKEND, case)):
        refused = run(*selector)
        assert refused.returncode == 2 and "Command:" not in refused.stdout, refused.stdout
