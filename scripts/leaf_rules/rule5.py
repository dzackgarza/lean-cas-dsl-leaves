"""Find communication channels outside the published leaf interface."""

import ast

from leaf_rules.tree import Tree

CASES = [
    (
        "backends/beta.py",
        "    return value\n",
        '    open("/data/value", "w").write(str(value))\n    return value\n',
        "rule 5: backends/beta.py:7 uses open",
    ),
]


def names(expr: ast.AST, context: type[ast.expr_context] = ast.Load) -> set[str]:
    return {
        node.id for node in ast.walk(expr)
        if isinstance(node, ast.Name) and isinstance(node.ctx, context)
    }


def temporary_names(module: ast.Module) -> set[str]:
    """Compute the file-wide closure, independent of the order of assignments."""
    temporary = {"tempfile"}
    assignments = []
    for node in ast.walk(module):
        if isinstance(node, ast.ImportFrom) and node.module == "tempfile":
            temporary.update(item.asname or item.name for item in node.names)
        elif isinstance(node, ast.Assign):
            targets = {name for target in node.targets for name in names(target, ast.Store)}
            assignments.append((targets, names(node.value)))
        elif isinstance(node, ast.withitem) and node.optional_vars is not None:
            assignments.append((names(node.optional_vars, ast.Store), names(node.context_expr)))

    while True:
        before = len(temporary)
        for targets, dependencies in assignments:
            if temporary.intersection(dependencies):
                temporary.update(targets)
        if len(temporary) == before:
            return temporary


def mode_literal(expr: ast.expr) -> bool:
    return (
        isinstance(expr, ast.Constant)
        and isinstance(expr.value, str)
        and bool(expr.value)
        and set(expr.value) <= set("rwaxbt+")
    )


def write_method(call: ast.Call, temporary: set[str]) -> str | None:
    func = call.func
    if isinstance(func, ast.Attribute) and func.attr in {"write_text", "write_bytes"}:
        return None if temporary.intersection(names(func.value)) else func.attr

    keywords = {arg.arg: arg.value for arg in call.keywords}
    mode = keywords.get("mode")
    if isinstance(func, ast.Name) and func.id == "open":
        path = call.args[0] if call.args else keywords.get("file")
        if path is not None and temporary.intersection(names(path)):
            return None
        if mode is None and len(call.args) >= 2:
            mode = call.args[1]
        if mode is not None and not isinstance(mode, ast.Constant):
            return "open"
    elif isinstance(func, ast.Attribute) and func.attr == "open":
        if temporary.intersection(names(func.value)):
            return None
        if call.args and temporary.intersection(names(call.args[0])):
            return None
        if mode is None:
            mode = next((arg for arg in call.args[:2] if mode_literal(arg)), None)
    else:
        return None
    if isinstance(mode, ast.Constant) and isinstance(mode.value, str):
        if set(mode.value).intersection("wax+"):
            return "open"
    return None


def findings(tree: Tree) -> list[str]:
    messages = []
    for path, source in tree.sources.items():
        temporary = temporary_names(source.syntax)
        found = set()
        for node in ast.walk(source.syntax):
            if isinstance(node, ast.Call):
                method = write_method(node, temporary)
                if method is not None:
                    found.add((node.lineno, method))
                continue
            if isinstance(node, ast.Import):
                modules = [item.name for item in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                modules = [node.module]
            else:
                continue
            for module in modules:
                root = module.partition(".")[0]
                if root in {"socket", "multiprocessing", "pickle", "shelve"}:
                    found.add((node.lineno, root))
        for line, name in sorted(found):
            messages.append(f"rule 5: {path}:{line} uses {name}")
    return messages
