"""A correction left unstaged must not conceal a broken leaf manifest from Git."""

import os
import shutil
import subprocess
from pathlib import Path


def test_commit_checks_the_staged_manifest(tmp_path: Path) -> None:
    """Commit a valid manifest, then repair a truncated edit only in the worktree."""
    git = ["git", "-C", str(tmp_path)]
    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).splitlines()
    env = {key: value for key, value in os.environ.items() if key not in local and not key.startswith("SPECKIT_")}
    subprocess.run([*git, "init", "-q"], env=env, check=True)
    hooks = Path.home() / "ai-review-ci" / "repo-hooks"
    subprocess.run([*git, "config", "core.hooksPath", str(hooks)], env=env, check=True)
    shutil.copyfile("justfile", tmp_path / "justfile")
    for path in Path.cwd().iterdir():
        if path.name in {"backends", "scripts", "contract.pin"}:
            (tmp_path / path.name).symlink_to(path)

    manifest = tmp_path / "leaves.json"
    source = Path("leaves.json").read_bytes()
    manifest.write_bytes(source)
    stage = [*git, "add", "leaves.json"]
    commit = [*git, "-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "Manifest"]
    subprocess.run([*git, "add", "-A"], env=env, check=True)
    fixture_env = dict(env, SPECKIT_TRIVIAL="1")
    subprocess.run(commit, env=fixture_env, check=True)

    manifest.write_bytes(source.rstrip()[:-1])
    subprocess.run(stage, env=env, check=True)
    manifest.write_bytes(source)
    result = subprocess.run(commit, env=fixture_env, check=False)
    assert result.returncode == 1
