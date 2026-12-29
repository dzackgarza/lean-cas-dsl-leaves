"""Check the Python leaves against the manifest and the pinned declarations."""

import argparse
import os
import subprocess
import tempfile
import urllib.request
from pathlib import Path

from leaf_rules import rule1, rule2, rule3, rule4, rule5
from leaf_rules.example import changed_tree
from leaf_rules.tree import Tree, read_tree

EXPORT = "api/declared-ports.json"
SOURCE = "https://raw.githubusercontent.com/dzackgarza/lean-cas-dsl-leaf-contracts"
CHECKOUT = "../lean-cas-dsl-leaf-contracts"
RULES = (rule1, rule2, rule3, rule4, rule5)


def declared_ports(root: Path, contract: Path | None) -> str:
    """Prefer an explicit export, then the pinned Git object, then the cached download."""
    if contract is not None:
        return (contract / EXPORT).read_text(encoding="utf-8")

    pin = (root / "contract.pin").read_text(encoding="utf-8").strip()
    checkout = root / CHECKOUT
    if checkout.is_dir():
        env = os.environ.copy()
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX"):
            env.pop(key, None)
        result = subprocess.run(
            ["git", "-C", str(checkout), "show", f"{pin}:{EXPORT}"],
            capture_output=True,
            encoding="utf-8",
            env=env,
        )
        if result.returncode == 0:
            return result.stdout

    cached = root / ".cache" / "declared-ports" / f"{pin}.json"
    if not cached.exists():
        cached.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cached.parent) as directory:
            download = Path(directory) / "ports.json"
            with urllib.request.urlopen(f"{SOURCE}/{pin}/{EXPORT}", timeout=30) as response:
                download.write_bytes(response.read())
            download.replace(cached)
    return cached.read_text(encoding="utf-8")


def findings(tree: Tree) -> list[str]:
    return [message for rule in RULES for message in rule.findings(tree)]


def self_test() -> int:
    cases = [(changed_tree(), [])]
    for rule in RULES:
        for path, old, new, message in rule.CASES:
            cases.append((changed_tree(path, old, new), [message]))

    failed = False
    for tree, expected in cases:
        actual = findings(tree)
        if actual != expected:
            print(f"leaf rules self-test: expected {expected}, found {actual}")
            failed = True
    if failed:
        return 1
    print(f"leaf rules self-test: {len(cases)} cases ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, metavar="DIR", help="use the export in DIR")
    parser.add_argument("--self-test", action="store_true", help="check the built-in examples")
    args = parser.parse_args()
    if args.self_test:
        return self_test()

    root = Path(__file__).resolve().parents[1]
    tree = read_tree(root, declared_ports(root, args.contract))
    messages = findings(tree)
    if messages:
        for message in messages:
            print(message)
        return 1
    print(
        f"leaf rules: {len(tree.backends)} backends, "
        f"{len(tree.registrations)} registrations, 0 findings"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
