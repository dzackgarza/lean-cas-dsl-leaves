"""Check each manifest operation and input against the published declarations."""

from leaf_rules.tree import Tree

CASES = [
    (
        "leaves.json",
        '"input": "obj.set", "backend": "alpha"',
        '"input": "obj.bag", "backend": "alpha"',
        "rule 2: obj.bag is not declared by the contract",
    ),
]


def findings(tree: Tree) -> list[str]:
    names = {name for row in tree.registrations for name in (row.operation, row.input)}
    return [
        f"rule 2: {name} is not declared by the contract"
        for name in sorted(names)
        if name.partition("#")[0] not in tree.declared
    ]
