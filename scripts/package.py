"""Make a source-free installation of the backends launched by leaves*.json."""

import ast
import json
import py_compile
import shutil
import sys
from pathlib import Path

SAGE = "/sage/.venv/bin/python3"


def local_imports(tree, files):
    """Resolve modules in the flat backend directory, ignoring symbols and aliases."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [item.name for item in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level <= 1:
            if node.module is None or (node.level == 0 and node.module == "backends"):
                names = [item.name for item in node.names]
            else:
                names = [node.module]
        else:
            continue
        for name in names:
            module = name.removeprefix("backends.")
            if module in files:
                yield files[module]


def package_inputs(root):
    """Rewrite the entry points and follow local dependencies once per source."""
    files = {p.stem: p.relative_to(root).as_posix() for p in (root / "backends").glob("*.py")}
    manifests = {}
    pending = set()
    for path in sorted(root.glob("leaves*.json")):
        manifest = json.loads(path.read_text())
        for entry in manifest["backends"]:
            args = entry["args"]
            targets = [arg for arg in args if arg in files.values()]
            if len(targets) != 1:
                raise ValueError(f"expected one backend script for {entry['name']}")
            script = targets[0]
            pending.add(script)
            entry["command"] = SAGE
            args[args.index(script)] = script + "c"
        manifests[path.name] = manifest

    sources = set()
    while pending:
        script = pending.pop()
        sources.add(script)
        text = (root / script).read_text()
        imports = local_imports(ast.parse(text, script), files)
        pending.update(path for path in imports if path not in sources)
    return manifests, sources


def package(root, destination):
    """The interpreter and every source file must match the installed entry points."""
    if sys.executable != SAGE:
        sys.exit(f"package: start this program with {SAGE}")
    destination.mkdir()
    manifests, sources = package_inputs(root)
    (destination / "backends").mkdir()
    for script in sorted(sources):
        py_compile.compile(str(root / script), cfile=str(destination / (script + "c")), doraise=True)
    shutil.copyfile(root / "contract.pin", destination / "contract.pin")
    for name, manifest in manifests.items():
        (destination / name).write_text(json.dumps(manifest, indent=2) + "\n")
    expected = {"contract.pin", "backends", *manifests, *(path + "c" for path in sources)}
    actual = {path.relative_to(destination).as_posix() for path in destination.rglob("*")}
    if actual != expected:
        raise ValueError(f"incorrect package inventory: {sorted(actual ^ expected)}")
    print(f"package {len(manifests)} manifests, {len(sources)} compiled files")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: package.py DIR")
    package(Path(__file__).resolve().parents[1], Path(sys.argv[1]))
