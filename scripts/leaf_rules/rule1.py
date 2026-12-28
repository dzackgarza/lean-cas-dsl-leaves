"""Find direct uses of a backend in the code reachable from any backend."""

import ast
from pathlib import Path

from leaf_rules.tree import Source, Tree

CASES = [
    (
        "backends/codec.py",
        "def number(value):\n",
        "import beta\n\n\ndef number(value):\n",
        "rule 1: backends/codec.py uses backends/beta.py",
    ),
]


def references(source: Source, files: dict[str, str]) -> set[str]:
    names = set()
    for node in ast.walk(source.syntax):
        if isinstance(node, ast.alias):
            names.update(node.name.split("."))
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.update(node.module.split("."))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            names.add(node.value)
            names.update(stem for stem in files if f"{stem}.py" in node.value)
    return {files[name] for name in names if name in files}


def findings(tree: Tree) -> list[str]:
    files = {Path(path).stem: path for path in tree.sources}
    pending = list(tree.backends)
    visited = set()
    violations = []
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        visited.add(path)
        for target in references(tree.sources[path], files) - {path}:
            if target in tree.backends:
                violations.append((path, target))
            elif target not in visited:
                pending.append(target)
    return [f"rule 1: {path} uses {target}" for path, target in sorted(violations)]
