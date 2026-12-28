"""Locate references to the kernel and its tests, including in comments."""

import re

from leaf_rules.tree import Tree

CASES = [
    (
        "backends/codec.py",
        "def number(value):\n",
        "def number(value):  # as in tests/core\n",
        "rule 4: backends/codec.py:1 names tests/core",
    ),
]

CONSUMER = re.compile(r"CasElaborator|tests/(?:acceptance|core|fixed|generated)")


def findings(tree: Tree) -> list[str]:
    return [
        f"rule 4: {path}:{number} names {match[0]}"
        for path, source in tree.sources.items()
        for number, line in enumerate(source.text.splitlines(), 1)
        for match in CONSUMER.finditer(line)
    ]
