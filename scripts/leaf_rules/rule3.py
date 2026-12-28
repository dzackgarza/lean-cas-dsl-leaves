"""Compare static serve tables with the full operation names registered for each file."""

import ast
from collections import Counter

from leaf_rules.tree import Tree

CASES = [
    (
        "backends/beta.py",
        '{LIFT + "#obj": lift}',
        '{LIFT + "#obj": lift, "op.size": lift}',
        "rule 3: backends/beta.py handles unregistered op.size",
    ),
    (
        "backends/alpha.py",
        '{"op.size": size}',
        "{}",
        "rule 3: backends/alpha.py has no handler for op.size",
    ),
    (
        "backends/beta.py",
        '{LIFT + "#obj": lift}',
        '{LIFT + "#obj": lift, lift(LIFT): lift}',
        "rule 3: backends/beta.py:10 handler key is not constant",
    ),
]


def module_constants(module: ast.Module) -> dict[str, ast.expr]:
    stores = Counter(
        node.id for node in ast.walk(module)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    )
    constants = {}
    for statement in module.body:
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
            name = statement.targets[0]
            if isinstance(name, ast.Name) and stores[name.id] == 1:
                constants[name.id] = statement.value
    return constants


def resolve(
    expr: ast.expr, constants: dict[str, ast.expr], seen: frozenset[str] = frozenset()
) -> str | ast.Dict | None:
    """Follow only literal tables, string sums and acyclic name references."""
    if isinstance(expr, ast.Dict):
        return expr
    if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
        return expr.value
    if isinstance(expr, ast.Name) and expr.id in constants and expr.id not in seen:
        return resolve(constants[expr.id], constants, seen | {expr.id})
    if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
        left = resolve(expr.left, constants, seen)
        right = resolve(expr.right, constants, seen)
        if isinstance(left, str) and isinstance(right, str):
            return left + right
    return None


def handler_keys(module: ast.Module) -> tuple[set[str], list[int]]:
    constants = module_constants(module)
    keys = set()
    unknown = []
    for call in ast.walk(module):
        if not isinstance(call, ast.Call):
            continue
        match call.func:
            case ast.Name(id="serve") | ast.Attribute(attr="serve"):
                table = resolve(call.args[-1], constants) if call.args else None
            case _:
                continue
        if not isinstance(table, ast.Dict):
            unknown.append(call.lineno)
            continue
        for key, value in zip(table.keys, table.values, strict=True):
            if key is None:
                unknown.append(value.lineno)
                continue
            name = resolve(key, constants)
            if isinstance(name, str):
                keys.add(name)
            else:
                unknown.append(key.lineno)
    return keys, unknown


def findings(tree: Tree) -> list[str]:
    messages = []
    for path, backends in tree.backends.items():
        registered = {row.operation for row in tree.registrations if row.backend in backends}
        keys, unknown = handler_keys(tree.sources[path].syntax)
        for key in sorted(keys - registered):
            messages.append(f"rule 3: {path} handles unregistered {key}")
        for line in sorted(unknown):
            messages.append(f"rule 3: {path}:{line} handler key is not constant")
        if not unknown:
            for key in sorted(registered - keys):
                messages.append(f"rule 3: {path} has no handler for {key}")
    return messages
