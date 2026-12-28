"""The files, the manifest and the contract names that the five leaf rules read."""

from __future__ import annotations

import ast
import json
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Source:
    """One Python file of `backends/`, with its text and its syntax tree."""

    text: str
    syntax: ast.Module


@dataclass(frozen=True)
class Registration:
    operation: str
    input: str
    backend: str


@dataclass(frozen=True)
class Tree:
    """`sources` has the path of each file of `backends/`, and `backends` for the path of
    each file that the manifest starts the names of the entries that start it."""

    sources: dict[str, Source]
    backends: dict[str, frozenset[str]]
    registrations: tuple[Registration, ...]
    declared: frozenset[str]


def identifiers(value: object) -> Iterator[str]:
    """Yield port identifiers in all objects and arrays of a contract."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "id" and isinstance(item, str):
                yield item
            else:
                yield from identifiers(item)
    elif isinstance(value, list):
        for item in value:
            yield from identifiers(item)


def read_tree(root: Path, declared_ports: str) -> Tree:
    """Read the sources without running a backend and resolve the manifest against them."""
    sources = {}
    for file in sorted((root / "backends").glob("*.py")):
        path = file.relative_to(root).as_posix()
        text = file.read_text(encoding="utf-8")
        sources[path] = Source(text, ast.parse(text, path))

    manifest = json.loads((root / "leaves.json").read_text(encoding="utf-8"))
    started: dict[str, set[str]] = {}
    names = set()
    for entry in manifest["backends"]:
        name = entry["name"]
        files = [arg for arg in entry.get("args", []) if arg in sources]
        if len(files) != 1:
            raise ValueError(f"the entry {name} does not start one file of backends/")
        started.setdefault(files[0], set()).add(name)
        names.add(name)

    registrations = []
    for row in manifest["registrations"]:
        backend = row["backend"]
        if backend not in names:
            raise ValueError(f"a registration names the unknown backend {backend}")
        registrations.append(Registration(row["operation"], row["input"], backend))

    return Tree(
        sources,
        {path: frozenset(started[path]) for path in sorted(started)},
        tuple(registrations),
        frozenset(identifiers(json.loads(declared_ports))),
    )
