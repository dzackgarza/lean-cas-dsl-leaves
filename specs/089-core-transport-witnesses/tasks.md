<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for core transport witnesses (dzackgarza/lean-cas-dsl-leaves#11)

- **Feature:** `089-core-transport-witnesses`
- **Workflow:** `owner-sdd`

## Milestone v1.1: The five rules for a leaf are checked at each commit
- **Deliverable:** A check that refuses a backend which breaks one of the five rules, run by the commit recipe.
- **Inspect:** ``CONTRIBUTING.md` gives the five rules with the reason for each; a reader can judge whether they separate the backends. After `echo 'import sage_modules' >> backends/sage_symbolic.py` the command `python3 scripts/check_leaf_rules.py` prints `rule 1: backends/sage_symbolic.py uses backends/sage_modules.py``
- **Acceptance:** `just test-ci`
- **Budget:** 11h

### U01 (T032) — 1h [open-high]
Paths: scripts/leaf_rules/tree.py, scripts/leaf_rules/example.py, specs/089-core-transport-witnesses/tasks.md
- [x] T032 Read the files, the manifest and the contract names for the leaf rules. Role: integration. Agent: open-high. Proves: the five rules read one common description of a leaf repository. Full text: [records/v1.1.md](records/v1.1.md), section T032.
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, tempfile
from pathlib import Path
from leaf_rules.example import DECLARED_PORTS, FILES, changed_tree
from leaf_rules.tree import Registration, identifiers, read_tree

ports = {"id": "a", "x": [{"id": "b", "y": {"id": "c"}}, {"name": "d"}], "z": ["e"]}
assert sorted(identifiers(ports)) == ["a", "b", "c"]
tree = changed_tree()
assert sorted(tree.sources) == ["backends/alpha.py", "backends/beta.py", "backends/codec.py"]
assert tree.backends == {"backends/alpha.py": {"alpha"}, "backends/beta.py": {"beta"}}
assert tree.registrations == (
    Registration("op.size", "obj.set", "alpha"),
    Registration("op.lift#obj", "obj.set", "beta"),
)
assert tree.declared == {"op.size", "obj.set", "op.lift"}
assert tree.sources["backends/codec.py"].text == FILES["backends/codec.py"]
assert tree.sources["backends/codec.py"].syntax.body[0].name == "number"

two = changed_tree("leaves.json", '"backends/beta.py"', '"backends/alpha.py"')
assert two.backends == {"backends/alpha.py": {"alpha", "beta"}}
option = changed_tree("leaves.json", '["backends/beta.py"]', '["-B", "backends/beta.py"]')
assert option.backends == tree.backends
for case, error in [
    (("leaves.json", "backends/beta.py", "backends/none.py"), "the entry beta does not start one file of backends/"),
    (("leaves.json", '"backend": "beta"', '"backend": "gamma"'), "a registration names the unknown backend gamma"),
    (("backends/beta.py", "value", "x"), "'value' does not occur once in backends/beta.py"),
]:
    try:
        changed_tree(*case)
    except ValueError as raised:
        assert str(raised) == error, raised
    else:
        raise AssertionError(case)

real = read_tree(Path("."), DECLARED_PORTS)
manifest = json.loads(Path("leaves.json").read_text())
assert set(real.sources) == {str(path) for path in Path("backends").glob("*.py")}
assert set().union(*real.backends.values()) == {entry["name"] for entry in manifest["backends"]}
assert len(real.registrations) == len(manifest["registrations"]) > 0
assert not {"backends/wire.py", "backends/engine_python.py"} & set(real.backends)
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U21 (T037) — 1h [standard]
Paths: scripts/leaf_rules/tree.py, specs/089-core-transport-witnesses/research.md, specs/089-core-transport-witnesses/debt.md, specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md
- [x] T037 Reconcile the superseded T172 dependency in research, keep review progress on issue 11 and retain the exact reader declarations. Role: integration. Full text: [records/v1.1.md](records/v1.1.md), section T037. *(after: T032)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, tempfile
from pathlib import Path
from leaf_rules.example import DECLARED_PORTS, FILES, changed_tree
from leaf_rules.tree import Registration, identifiers, read_tree

ports = {"id": "a", "x": [{"id": "b", "y": {"id": "c"}}, {"name": "d"}], "z": ["e"]}
assert sorted(identifiers(ports)) == ["a", "b", "c"]
tree = changed_tree()
assert sorted(tree.sources) == ["backends/alpha.py", "backends/beta.py", "backends/codec.py"]
assert tree.backends == {"backends/alpha.py": {"alpha"}, "backends/beta.py": {"beta"}}
assert tree.registrations == (
    Registration("op.size", "obj.set", "alpha"),
    Registration("op.lift#obj", "obj.set", "beta"),
)
assert tree.declared == {"op.size", "obj.set", "op.lift"}
assert tree.sources["backends/codec.py"].text == FILES["backends/codec.py"]
assert tree.sources["backends/codec.py"].syntax.body[0].name == "number"

two = changed_tree("leaves.json", '"backends/beta.py"', '"backends/alpha.py"')
assert two.backends == {"backends/alpha.py": {"alpha", "beta"}}
option = changed_tree("leaves.json", '["backends/beta.py"]', '["-B", "backends/beta.py"]')
assert option.backends == tree.backends
for case, error in [
    (("leaves.json", "backends/beta.py", "backends/none.py"), "the entry beta does not start one file of backends/"),
    (("leaves.json", '"backend": "beta"', '"backend": "gamma"'), "a registration names the unknown backend gamma"),
    (("backends/beta.py", "value", "x"), "'value' does not occur once in backends/beta.py"),
]:
    try:
        changed_tree(*case)
    except ValueError as raised:
        assert str(raised) == error, raised
    else:
        raise AssertionError(case)

real = read_tree(Path("."), DECLARED_PORTS)
manifest = json.loads(Path("leaves.json").read_text())
assert set(real.sources) == {str(path) for path in Path("backends").glob("*.py")}
assert set().union(*real.backends.values()) == {entry["name"] for entry in manifest["backends"]}
assert len(real.registrations) == len(manifest["registrations"]) > 0
assert not {"backends/wire.py", "backends/engine_python.py"} & set(real.backends)
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```
Compare the recorded order with cas-dsl 001 T182, T183, T184 and T172 and with local T006, T007 and T008. Check that the original T032 example and declarations are unchanged. Review progress belongs to issue 11.

### U22 (T038) — 1h [standard]
Paths: specs/089-core-transport-witnesses/spec.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/checklists/requirements.md, specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md
- [x] T038 Give the reader precise identifier semantics, link the qualification order to the consumer and account for the returned units in the derived inventory. Role: integration. Full text: [records/v1.1.md](records/v1.1.md), section T038. *(after: T037)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, tempfile
from pathlib import Path
from leaf_rules.example import DECLARED_PORTS, FILES, changed_tree
from leaf_rules.tree import Registration, identifiers, read_tree

ports = {"id": "a", "x": [{"id": "b", "y": {"id": "c"}}, {"name": "d"}], "z": ["e"]}
assert sorted(identifiers(ports)) == ["a", "b", "c"]
assert list(identifiers({"id": [{"id": "inside"}, {"id": 3}]})) == ["inside"]
tree = changed_tree()
assert sorted(tree.sources) == ["backends/alpha.py", "backends/beta.py", "backends/codec.py"]
assert tree.backends == {"backends/alpha.py": {"alpha"}, "backends/beta.py": {"beta"}}
assert tree.registrations == (
    Registration("op.size", "obj.set", "alpha"),
    Registration("op.lift#obj", "obj.set", "beta"),
)
assert tree.declared == {"op.size", "obj.set", "op.lift"}
assert tree.sources["backends/codec.py"].text == FILES["backends/codec.py"]
assert tree.sources["backends/codec.py"].syntax.body[0].name == "number"

two = changed_tree("leaves.json", '"backends/beta.py"', '"backends/alpha.py"')
assert two.backends == {"backends/alpha.py": {"alpha", "beta"}}
option = changed_tree("leaves.json", '["backends/beta.py"]', '["-B", "backends/beta.py"]')
assert option.backends == tree.backends
for case, error in [
    (("leaves.json", "backends/beta.py", "backends/none.py"), "the entry beta does not start one file of backends/"),
    (("leaves.json", '"backend": "beta"', '"backend": "gamma"'), "a registration names the unknown backend gamma"),
    (("backends/beta.py", "value", "x"), "'value' does not occur once in backends/beta.py"),
]:
    try:
        changed_tree(*case)
    except ValueError as raised:
        assert str(raised) == error, raised
    else:
        raise AssertionError(case)

real = read_tree(Path("."), DECLARED_PORTS)
manifest = json.loads(Path("leaves.json").read_text())
assert set(real.sources) == {str(path) for path in Path("backends").glob("*.py")}
assert set().union(*real.backends.values()) == {entry["name"] for entry in manifest["backends"]}
assert len(real.registrations) == len(manifest["registrations"]) > 0
assert not {"backends/wire.py", "backends/engine_python.py"} & set(real.backends)
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```
Verify the T032 prefix and example byte for byte. Follow the checklist links to the qualification order and confirm that the inventory and the record agree with the task document, including the deletion in T037.

### U23 (T039) — 1h [frontier]
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/spec.md
- [x] T039 Distinguish the deleted file from the input of the qualification link. Role: integration. Agent: frontier. See [records/v1.1.md](records/v1.1.md), section T039. *(after: T038)*
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import subprocess
from pathlib import Path
def history(*args):
    return subprocess.check_output(["git", *args], text=True)
root = "specs/089-core-transport-witnesses/"
def record(rev):
    return history("show", rev + ":" + root + "tasks.md").split("### Unit 1: T032")[1].split("\n### Unit")[0]
original = record("bd32c9d1")
assert record("aaab410a") == original
assert record("8489d6ac") == original.replace("- [ ] T032", "- [x] T032")
for sha, task in [("8489d6ac", "T032"), ("52848520", "T037"), ("ac242336", "T038")]:
    assert history("show", "-s", "--format=%(trailers:key=Spec-Kit-Tasks,valueonly)", sha).strip() == task
    text = history("show", sha + ":" + root + "tasks.md")
    paths = text.split(": " + task + "\nPaths: ", 1)[1].splitlines()[0].split(", ")
    changed = history("diff", "--name-only", sha + "^", sha).splitlines()
    assert set(paths) == {p for p in changed if not p.startswith("records/timing/")}
assert history("diff", "--diff-filter=D", "--name-only", "8489d6ac", "52848520").strip() == root + "debt.md"
assert not Path(root + "debt.md").exists()
assert not history("diff", "52848520", "ac242336", "--", root + "research.md")
print("reader paths verified")
PY
reader paths verified
$ just test-commit; echo $?
...
0
```

### U02 (T033) — 1h [open-high]
Paths: scripts/leaf_rules/rule1.py, specs/089-core-transport-witnesses/tasks.md
- [x] T033 Leaf rule 1: no backend uses another backend. Role: integration. Agent: open-high. Proves: a leaf reaches other leaves only through the published interface. Full text: [records/v1.1.md](records/v1.1.md), section T033. *(after: T032)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
from pathlib import Path
from leaf_rules import rule1
from leaf_rules.example import DECLARED_PORTS, changed_tree
from leaf_rules.tree import read_tree

ALPHA, BETA, CODEC = (f"backends/{name}.py" for name in ("alpha", "beta", "codec"))
A, C = "from codec import number\n", "def number(value):\n"
yes = [f"rule 1: {ALPHA} uses {BETA}"]
helper = [f"rule 1: {CODEC} uses {BETA}"]
cases = [
    ((), []),
    ((ALPHA, A, A + "import beta\n"), yes),
    ((ALPHA, A, A + "import os, beta as other\n"), yes),
    ((ALPHA, A, A + "import beta\nfrom beta import lift\n"), yes),
    ((ALPHA, A, A + "from beta import lift\n"), yes),
    ((ALPHA, A, A + "from backends import beta\n"), yes),
    ((ALPHA, A, A + "import backends.beta\n"), yes),
    ((ALPHA, "    return number", "    import beta\n    return number"), yes),
    ((ALPHA, A, A + 'import importlib\nimportlib.import_module("beta")\n'), yes),
    ((ALPHA, A, A + 'OTHER = "/srv/backends/beta.py"\n'), yes),
    ((ALPHA, A, A + 'OTHER = "the beta function"\n'), []),
    ((ALPHA, A, A + "import betamax\nimport alpha\n"), []),
    ((CODEC, C, "import beta\n" + C), helper),
    ((CODEC, C, "import alpha\n" + C), [f"rule 1: {CODEC} uses {ALPHA}"]),
]
for change, expected in cases:
    assert rule1.findings(changed_tree(*change)) == expected, (change, expected)
# A helper counts only when a backend uses it, also through another helper.
for start, expected in [(A, helper), ("def number(value):\n    return value\n", [])]:
    tree = changed_tree(ALPHA, A, start)
    tree.sources[CODEC] = changed_tree(CODEC, C, "import beta\n" + C).sources[CODEC]
    assert rule1.findings(tree) == expected, start
tree = changed_tree(CODEC, C, "import deep\n" + C)
tree.sources["backends/deep.py"] = changed_tree(CODEC, C, "import beta, codec\n" + C).sources[CODEC]
assert rule1.findings(tree) == [f"rule 1: backends/deep.py uses {BETA}"]
for path, old, new, message in rule1.CASES:
    assert rule1.findings(changed_tree(path, old, new)) == [message]
assert len(rule1.CASES) == 1
assert rule1.findings(read_tree(Path("."), DECLARED_PORTS)) == []
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U03 (T034) — 1h [open-standard]
Paths: scripts/leaf_rules/rule2.py, scripts/leaf_rules/rule4.py, specs/089-core-transport-witnesses/tasks.md
- [x] T034 Leaf rules 2 and 4: declared operations, and no reference to the consumers. Role: integration. Agent: open-standard. Proves: each registration has a published meaning, and a leaf is written without knowledge of the program and the tests that use it. Full text: [records/v1.1.md](records/v1.1.md), section T034. *(after: T032)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
from pathlib import Path
from leaf_rules import rule2, rule4
from leaf_rules.example import DECLARED_PORTS, changed_tree
from leaf_rules.tree import read_tree

M = "leaves.json"
first = '"operation": "op.size", "input": "obj.set"'
cases = [
    ((), []),
    ((M, first, '"operation": "op.size", "input": "obj.bag"'), ["obj.bag"]),
    ((M, first, '"operation": "op.norm", "input": "obj.set"'), ["op.norm"]),
    ((M, first, '"operation": "op.norm", "input": "obj.bag"'), ["obj.bag", "op.norm"]),
    ((M, first, '"operation": "op.norm", "input": "op.norm"'), ["op.norm"]),
    ((M, first, '"operation": "op.size#a#b", "input": "obj.set#x"'), []),
    ((M, "op.lift#obj", "op.lif#obj"), ["op.lif#obj"]),
    ((M, "op.lift#obj", "op.lift.obj"), ["op.lift.obj"]),
    ((M, "op.lift#obj", "op"), ["op"]),
]
for change, identifiers in cases:
    expected = [f"rule 2: {name} is not declared by the contract" for name in identifiers]
    assert rule2.findings(changed_tree(*change)) == expected, (change, expected)
for path, old, new, message in rule2.CASES:
    assert rule2.findings(changed_tree(path, old, new)) == [message]
assert len(rule2.CASES) == 1

CODEC, C = "backends/codec.py", "def number(value):\n"
cases = [
    ("", []),
    ("# CasElaborator\n", [(1, "CasElaborator")]),
    ('X = "../tests/acceptance/a.py"\n', [(1, "tests/acceptance")]),
    ("\n# tests/core, tests/fixed\n", [(2, "tests/core"), (2, "tests/fixed")]),
    ('"""\ntests/generated\n"""\n', [(2, "tests/generated")]),
    ("# tests/scenarios, tests/leaf_process.py, tests\n", []),
]
for text, found in cases:
    expected = [f"rule 4: {CODEC}:{line} names {name}" for line, name in found]
    assert rule4.findings(changed_tree(CODEC, C, text + C)) == expected, (text, expected)
last = changed_tree("backends/beta.py", "    return value\n", "    return value  # tests/core\n")
assert rule4.findings(last) == ["rule 4: backends/beta.py:7 names tests/core"]
for path, old, new, message in rule4.CASES:
    assert rule4.findings(changed_tree(path, old, new)) == [message]
assert len(rule4.CASES) == 1
assert rule4.findings(read_tree(Path("."), DECLARED_PORTS)) == []
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U24 (T040) — 1h [frontier]
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/spec.md
- [x] T040 Clarify the declaration lookup and the handler key. Role: integration. Agent: frontier. Proves: declaration lookup and exact handler matching use the intended parts of a name. Full text: [records/v1.1.md](records/v1.1.md), section T040. *(after: T034)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, subprocess
from pathlib import Path
from leaf_rules import rule2
from leaf_rules.example import changed_tree
root = Path("specs/089-core-transport-witnesses")
def check(text):
    return json.loads(text.split('T034 id = "T034"')[1].split('    acceptance = ')[1].splitlines()[0])
original = subprocess.check_output(["git", "show", "33a3d499:" + str(root / "tasks.md")], text=True)
assert check(original) == check((root / "tasks.md").read_text())
assert check(original) == (root / "records/v1.1.md").read_text().split("## T034:")[1].split("### Accept\n")[1].split("\n## ")[0].strip()
assert rule2.findings(changed_tree()) == []
assert rule2.findings(changed_tree("leaves.json", "op.lift#obj", "op.lift.obj")) == [
    "rule 2: op.lift.obj is not declared by the contract"
]
print("declaration lookup verified")
PY
declaration lookup verified
$ just test-commit; echo $?
...
0
```

### U04 (T035) — 1h [open-high]
Paths: scripts/leaf_rules/rule3.py, specs/089-core-transport-witnesses/tasks.md
- [x] T035 Leaf rule 3: handlers and registrations agree. Role: integration. Agent: open-high. Proves: a backend answers exactly the operations that the manifest registers for it. Full text: [records/v1.1.md](records/v1.1.md), section T035. *(after: T032)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
from pathlib import Path
from leaf_rules import rule3
from leaf_rules.example import DECLARED_PORTS, changed_tree
from leaf_rules.tree import read_tree

ALPHA, BETA, M = "backends/alpha.py", "backends/beta.py", "leaves.json"
A, B = '{"op.size": size}', '{LIFT + "#obj": lift}'
more = lambda path, key: f"rule 3: {path} handles unregistered {key}"
less = lambda path, key: f"rule 3: {path} has no handler for {key}"
open_ = lambda path, line: f"rule 3: {path}:{line} handler key is not constant"
cases = [
    ((), []),
    ((ALPHA, A, '{"op.size": size, "op.lift": size, "a": size}'), [more(ALPHA, "a"), more(ALPHA, "op.lift")]),
    ((ALPHA, A, "{}"), [less(ALPHA, "op.size")]),
    ((ALPHA, A, '{"op.sizes": size}'), [more(ALPHA, "op.sizes"), less(ALPHA, "op.size")]),
    ((BETA, B, "{LIFT: lift}"), [more(BETA, "op.lift"), less(BETA, "op.lift#obj")]),
    ((BETA, B, '{"op." + ("lift" + "#obj"): lift}'), []),
    ((BETA, 'LIFT = "op.lift"', 'STEM = "op."\nLIFT = STEM + "lift"'), []),
    ((BETA, 'LIFT = "op.lift"', 'LIFT = "op.lift"\nLIFT = "op.size"'), [open_(BETA, 11)]),
    ((BETA, 'LIFT = "op.lift"', "LIFT = LIFT"), [open_(BETA, 10)]),
    ((BETA, B, "{\n    lift(LIFT): lift,\n}"), [open_(BETA, 11)]),
    ((BETA, B, "{**{LIFT: lift}}"), [open_(BETA, 10)]),
    ((BETA, B, "dict([(LIFT, lift)])"), [open_(BETA, 10)]),
    ((BETA, 'serve("beta", "1", "0.1.0", ' + B + ")", "TABLE = " + B + '\nserve("beta", "1", "0.1.0", TABLE)'), []),
    ((BETA, 'serve("beta"', 'print({"op.other": lift})\nserve("beta"'), []),
    ((BETA, 'serve("beta", "1", "0.1.0", ' + B + ")\n", ""), [less(BETA, "op.lift#obj")]),
    ((M, '"input": "obj.set", "backend": "alpha"', '"input": "obj.set", "backend": "beta"'),
     [more(ALPHA, "op.size"), less(BETA, "op.size")]),
    ((M, '"backends/beta.py"', '"backends/alpha.py"'), [less(ALPHA, "op.lift#obj")]),
]
for change, expected in cases:
    found = rule3.findings(changed_tree(*change))
    assert found == expected, (change, expected, found)
for path, old, new, message in rule3.CASES:
    assert rule3.findings(changed_tree(path, old, new)) == [message]
assert len(rule3.CASES) == 3
assert rule3.findings(read_tree(Path("."), DECLARED_PORTS)) == []
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U25 (T041) — 1h [frontier]
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/092-closing-category/records/v1.19.md
- [x] T041 Preserve the large subset case and identify the handler changes. Role: integration. Agent: frontier. Proves: the test of the full list retains its original time check and the handler unit has its original scope. Full text: [records/v1.1.md](records/v1.1.md), section T041. *(after: T035)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, subprocess
from pathlib import Path
from leaf_rules import rule3
from leaf_rules.example import changed_tree
def git(*args):
    return subprocess.check_output(["git", *args], text=True)
large = Path('specs/092-closing-category/records/v1.19.md')
before = git("show", f"a47ef428:{large}")
requirement = next(x for x in before.splitlines() if "test_large" in x)
actual = next(x for x in large.read_text().splitlines() if "test_large" in x)
assert actual.startswith(requirement) and "itertools.combinations(range(40), 3)" in actual
task = Path("specs/089-core-transport-witnesses/tasks.md")
def unit(document):
    return document.split("### Unit 4: T035")[1].split("### Unit ")[0].strip()
assert unit(task.read_text()) == unit(git("show", f"a053e2f:{task}"))
for rev, step in [("a47ef428", "revise-spec"), ("f78a36ca", "repair-artifacts"), ("a053e2f", "execute")]:
    body = git("show", "-s", "--format=%B", rev)
    assert "Spec-Kit-Run: 705b4ace" in body and "Spec-Kit-Step: git-commit-" + step in body
    assert ("Spec-Kit-Tasks: T035" in body) == (step == "execute")
authored = git("diff", "--name-only", "a053e2f^", "a053e2f", "--", ".", ":!records/timing/").splitlines()
assert authored == unit(task.read_text()).split("Paths: ")[1].splitlines()[0].split(", ")
for path, old, new, message in rule3.CASES:
    assert rule3.findings(changed_tree(path, old, new)) == [message]
assert len(rule3.CASES) == 3
print("large case and handler checks preserved")
PY
large case and handler checks preserved
$ just test-commit; echo $?
...
0
```

### U05 (T036) — 1h [open-high]
Paths: scripts/leaf_rules/rule5.py, specs/089-core-transport-witnesses/tasks.md
- [x] T036 Leaf rule 5: values leave a backend only as contract values. Role: integration. Agent: open-high. Proves: two leaves exchange no value outside the contract. Full text: [records/v1.1.md](records/v1.1.md), section T036. *(after: T032)*
  - Acceptance: At the root of the repository:
```console
$ PYTHONPATH=scripts python3 - <<'PY'
from pathlib import Path
from leaf_rules import rule5
from leaf_rules.example import DECLARED_PORTS, changed_tree
from leaf_rules.tree import read_tree

BETA, B = "backends/beta.py", "    return value\n"
cases = [
    ("", []),
    ("import socket", ["socket"]),
    ("import os, pickle as p", ["pickle"]),
    ("from multiprocessing import Pool", ["multiprocessing"]),
    ("from multiprocessing.shared_memory import SharedMemory", ["multiprocessing"]),
    ("import shelve, pickle", ["pickle", "shelve"]),
    ("import socketserver, json", []),
    ("socket = value", []),
    ('open("a")', []),
    ('open("w", "r")', []),
    ('open("a", "rb")', []),
    ('open("a", "w")', ["open"]),
    ('open("a", mode="ab")', ["open"]),
    ('open("a", "x")', ["open"]),
    ('open("a", "r+")', ["open"]),
    ('open("a", value)', ["open"]),
    ('import io; io.open("a", "w")', ["open"]),
    ('from pathlib import Path; Path("a").open("w")', ["open"]),
    ('from pathlib import Path; Path("a").open()', []),
    ('from pathlib import Path; Path("a").read_text()', []),
    ('from pathlib import Path; Path("a").write_text("b")', ["write_text"]),
    ('from pathlib import Path; Path("a").write_bytes(b"b")', ["write_bytes"]),
    ('import tempfile; tempfile.NamedTemporaryFile("w").write("b")', []),
    ('import tempfile; open(tempfile.mkstemp()[1], "w")', []),
    ('import tempfile; name = tempfile.mkdtemp(); path = name + "/a"; open(path, "w")', []),
    ('import tempfile; name = tempfile.mkdtemp(); open("a", "w")', ["open"]),
    ('from tempfile import mkdtemp; open(mkdtemp() + "/a", "w")', []),
    ('from tempfile import mkdtemp as new; open(new() + "/a", "w")', []),
]
for text, names in cases:
    expected = [f"rule 5: {BETA}:7 uses {name}" for name in names]
    found = rule5.findings(changed_tree(BETA, B, f"    {text}\n{B}"))
    assert found == expected, (text, expected, found)
block = """    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as directory:
        file = Path(directory) / "a"
        file.write_text("b")
        with file.open("w") as stream:
            stream.write("c")
    Path("a").write_text("d")
"""
assert rule5.findings(changed_tree(BETA, B, block + B)) == [f"rule 5: {BETA}:14 uses write_text"]
helper = changed_tree("backends/codec.py", "def number", "import pickle\n\n\ndef number")
assert rule5.findings(helper) == ["rule 5: backends/codec.py:1 uses pickle"]
for path, old, new, message in rule5.CASES:
    assert rule5.findings(changed_tree(path, old, new)) == [message]
assert len(rule5.CASES) == 1
assert rule5.findings(read_tree(Path("."), DECLARED_PORTS)) == []
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U06 (T010) — 1h [frontier]
Paths: scripts/check_leaf_rules.py, contract.pin, .gitignore, justfile, CONTRIBUTING.md, specs/089-core-transport-witnesses/tasks.md
- [x] T010 Check the five leaf rules at each commit. Role: leaf. Agent: frontier. Proves: a leaf reaches other leaves only through the published interface. Full text: [records/v1.1.md](records/v1.1.md), section T010. *(after: T032, T033, T034, T035, T036)*
  - Acceptance: The first test uses a copy of `scripts/` in a temporary directory, a small contract repository there, and no network.
```console
$ PYTHONPATH=scripts python3 - <<'PY'
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from leaf_rules.example import DECLARED_PORTS, FILES

ALPHA = "backends/alpha.py"


def run(root, *arguments):
    command = [sys.executable, str(root / "scripts/check_leaf_rules.py"), *arguments]
    done = subprocess.run(command, capture_output=True, text=True, cwd="/")
    return done.returncode, done.stdout, done.stderr


def write(file, text):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


ok = (0, "leaf rules: 2 backends, 2 registrations, 0 findings\n", "")
with tempfile.TemporaryDirectory() as directory:
    root, contract = Path(directory) / "leaves", Path(directory) / "elsewhere"
    shutil.copytree("scripts", root / "scripts")
    for name, text in FILES.items():
        write(root / name, text)
    write(contract / "api/declared-ports.json", DECLARED_PORTS)
    assert run(root, "--self-test") == (0, "leaf rules self-test: 8 cases ok\n", "")
    assert run(root, "--contract", str(contract)) == ok, run(root, "--contract", str(contract))
    write(root / ALPHA, FILES[ALPHA].replace("import tempfile\n", "import tempfile, pickle, beta\n"))
    expected = f"rule 1: {ALPHA} uses backends/beta.py\nrule 5: {ALPHA}:1 uses pickle\n"
    assert run(root, "--contract", str(contract)) == (1, expected, "")
    write(root / ALPHA, FILES[ALPHA])

    # The revision in contract.pin, from the cache and then from the checkout beside the repository.
    write(root / "contract.pin", "0" * 40 + "\n")
    cached = root / ".cache/declared-ports" / ("0" * 40 + ".json")
    write(cached, DECLARED_PORTS)
    assert run(root) == ok, run(root)
    checkout = Path(directory) / "lean-cas-dsl-leaf-contracts"
    git = ["git", "-C", str(checkout), "-c", "user.name=t", "-c", "user.email=t@example.org"]
    write(checkout / "api/declared-ports.json", DECLARED_PORTS)
    for arguments in (["init", "-q"], ["add", "."], ["commit", "-q", "--no-verify", "-m", "a"]):
        subprocess.run([*git, *arguments], check=True)
    pin = subprocess.run([*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout
    write(checkout / "api/declared-ports.json", "{}")
    assert run(root) == ok, run(root)
    cached.unlink()
    write(root / "contract.pin", pin)
    assert run(root) == ok, run(root)

    # A rule that no longer finds its case makes the self-test fail.
    rule = root / "scripts/leaf_rules/rule4.py"
    write(rule, rule.read_text() + "\n\ndef findings(tree):\n    return []\n")
    status, output, _ = run(root, "--self-test")
    message = "rule 4: backends/codec.py:1 names tests/core"
    assert (status, output) == (1, f"leaf rules self-test: expected ['{message}'], found []\n")

    # Without the revision at hand the program fetches it once and keeps it.
    sys.path.insert(0, str(root / "scripts"))
    import check_leaf_rules as program

    assert program.SOURCE == "https://raw.githubusercontent.com/dzackgarza/lean-cas-dsl-leaf-contracts"
    program.SOURCE = (Path(directory) / "remote").as_uri()
    write(Path(directory) / "remote" / ("1" * 40) / "api/declared-ports.json", DECLARED_PORTS)
    write(root / "contract.pin", "1" * 40 + "\n")
    assert program.declared_ports(root, None) == DECLARED_PORTS
    shutil.rmtree(Path(directory) / "remote")
    assert program.declared_ports(root, None) == DECLARED_PORTS
    assert run(root) == ok, run(root)
print("accepted")
PY
accepted
$ python3 scripts/check_leaf_rules.py --self-test && python3 scripts/check_leaf_rules.py; echo $?
leaf rules self-test: 8 cases ok
leaf rules: 11 backends, 115 registrations, 0 findings
0
$ echo 'import sage_modules' >> backends/sage_symbolic.py && just test-commit; echo $?
rule 1: backends/sage_symbolic.py uses backends/sage_modules.py
...
1
$ git checkout backends/sage_symbolic.py && just test-ci; echo $?
...
0
```

## Milestone v1.2: The Sage leaf answers cardinality through the contract
- **Deliverable:** A manifest that the pinned contract admits, and a Sage backend that answers the complete cardinality request for the six countable named sets, and a compiled package of the backends that other repositories run without their source.
- **Inspect:** ``just conformance` prints one line for each request. Among them are `ok obj.sets.fin(3) = finite(3)`, `ok obj.sets.integers() = aleph0()` and `ok obj.sets.rationals() = aleph0()`: ℤ and ℚ have the same cardinality ℵ₀. The request for the real numbers is answered with an error and not with ℵ₀.`
- **Acceptance:** `just conformance`
- **Budget:** 3h

### U07 (T009) — 3h [frontier]
Paths: leaves.json, backends/sage_backend.py, tests/conformance/**, scripts/package.py, justfile, docs/releases/v1.2.md
- [ ] T009 Admit the cardinality leaf and check it by requests on the wire. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: a leaf is usable from its published interface alone. Full text: [records/v1.2.md](records/v1.2.md), section T009. *(after: T010)*
  - Acceptance: ```console
$ bash -euo pipefail <<'SOURCE'
report=$(just conformance)
printf '%s\n' "$report"
test "$(printf '%s\n' "$report" | tail -1)" = 'conformance 13 cases  ok 13  mismatch 0'
SOURCE
ok obj.sets.fin(0) = finite(0)
ok obj.sets.fin(1) = finite(1)
ok obj.sets.fin(3) = finite(3)
ok obj.sets.fin(1000003) = finite(1000003)
ok obj.sets.naturals() = aleph0()
ok obj.sets.positive_naturals() = aleph0()
ok obj.sets.primes() = aleph0()
ok obj.sets.integers() = aleph0()
ok obj.sets.rationals() = aleph0()
ok meth.cardinality obj.sets.reals() error
ok meth.cardinality obj.sets.fin(-1) error
ok meth.cardinality obj.sets.fin(3) error
ok meth.unknown obj.sets.fin(3) unsupported
conformance 13 cases  ok 13  mismatch 0
$ bash -euo pipefail <<'TRIAL'
engine=${CAS_DOCKER:-}
if [[ -z $engine ]]; then
    engine=docker
    if [[ -x $HOME/bin/docker ]]; then engine=$HOME/bin/docker; fi
fi
socket=/run/user/$(id -u)/docker.sock
if [[ ! -v DOCKER_HOST && -S $socket ]]; then export DOCKER_HOST=unix://$socket; fi
source_dir=${CAS_DOCKER_SOURCE:-$PWD}
[[ "$source_dir" -ef "$PWD" ]]
"$engine" run --rm -i --volume "$source_dir:$PWD" --workdir "$PWD" \
    --tmpfs "$PWD/.git" --tmpfs "$PWD/.specify" \
    "${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}" bash -euo pipefail -s <<'PACKAGE'
test ! -e /tmp/package
/sage/.venv/bin/python3 scripts/package.py /tmp/package
test -s /tmp/package/leaves.json
cmp contract.pin /tmp/package/contract.pin
test -s /tmp/package/backends/sage_backend.pyc
test -s /tmp/package/backends/wire.pyc
find /tmp/package -name '*.py' | wc -l
test -z "$(find /tmp/package -name '*.py' -print -quit)"
report=$(python3 tests/conformance/run.py --root /tmp/package)
test "$(printf '%s\n' "$report" | tail -1)" = 'conformance 13 cases  ok 13  mismatch 0'
printf '%s\n' "$report" | tail -1
PACKAGE
echo "package trial passed"
TRIAL
package 1 manifests, 2 compiled files
0
conformance 13 cases  ok 13  mismatch 0
package trial passed
$ python3 scripts/check_leaf_rules.py || exit 1
leaf rules: 1 backends, 6 registrations, 0 findings
$ just test-commit; echo $?
...
0
```

The package creation, source count and second conformance run share one
fresh research container, filesystem and Sage interpreter. The workflow
requires both compiled files, an unchanged pin, no Python sources and a
successful run of the same thirteen cases. A missing, empty or failed
trial cannot produce the final confirmation.

SC-003 for v1.2 requires `docs/releases/v1.2.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.4a: Finite sets and maps in Sage
- **Deliverable:** A published revision whose Sage backend answers the requests for finite sets, maps, isomorphisms and squares of maps, and accepts its own returned maps as arguments.
- **Inspect:** ``just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_map_composition` prints the two maps of the test and the values 1, 0, 1 of their composite, which Sage computed; a reader can compose the two maps by hand and compare`
- **Acceptance:** `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps`
- **Budget:** 5h

### U08 (T013) — 2h [frontier]
Paths: contract.pin, backends/sage_backend.py, tests/leaf_process.py, tests/conformance/cardinality.json, tests/conformance/run.py
- [ ] T013 Speak the published protocol with the cardinality backend. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: the same thirteen answers are given after a change of the protocol. Full text: [records/v1.4.md](records/v1.4.md), section T013. *(after: T009, dzackgarza/lean-cas-dsl-leaves#10:T002, dzackgarza/lean-cas-dsl-leaf-contracts#16:T010, dzackgarza/cas-dsl#2:T303)*
  - Acceptance: - `just conformance` prints the lines of milestone v1.2 with the same values, except the line of the replaced case, and ends with `conformance 13 cases  ok 13  mismatch 0`.
- `grep -c 'method_invocation' backends/sage_backend.py` prints `0`.
- `cas-peer run` of the contract checkout, with `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `"status":"ok"`.
- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 6 registrations, 0 findings`.

### U09 (T001) — 3h [frontier]
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, tests/focus.tsv, docs/releases/v1.4a.md
- [ ] T001 Compute with finite sets and arbitrary maps between them. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `002.iso`, `002.cardinality`, `005.cardinality`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`. Agent: frontier. Proves: a map that the backend returned can be composed, evaluated and compared like any other. Full text: [records/v1.4.md](records/v1.4.md), section T001. *(after: T013)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_map_composition` prints `1 passed`.
- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.
- `just conformance` ends with `conformance 13 cases  ok 13  mismatch 0`.
- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 22 registrations, 0 findings`.
- `cas-peer run` of the contract checkout, with the scenario `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `"status":"ok"`.

SC-003 for v1.4a requires `docs/releases/v1.4a.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.4b: Sums and products in Sage
- **Deliverable:** A published revision whose Sage backend computes disjoint unions and products of finite sets with their maps and their universal maps.
- **Inspect:** ``just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_copair_returned_map` prints `1 passed`; the report shows the values 1, 0, 1 of the copairing`
- **Acceptance:** `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations`
- **Budget:** 3h

### U10 (T002) — 3h [frontier]
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.4b.md
- [ ] T002 Compute sums and products with their universal maps. Role: leaf. Items: `001.terminal`, `001.product`, `001.coproduct`, `001.compose`, `001.equal-maps`, `002.cardinality`, `062.coslice-forget`. Agent: frontier. Proves: injections, projections and universal maps are values that later requests use. Full text: [records/v1.4.md](records/v1.4.md), section T002. *(after: T001)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_copair_returned_map` prints `1 passed`.
- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.
- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.
- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 37 registrations, 0 findings`.
- `cas-peer run` of the contract checkout, with each of the four files in `tests/scenarios/core/` and the command of the manifest, prints `"status":"ok"`.
- `just test-push` exits 0.

SC-003 for v1.4b requires `docs/releases/v1.4b.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.5: Pointed sets in Sage
- **Deliverable:** A published revision whose Sage backend builds sets with a chosen point and the maps between them that preserve it, and returns the point, the set and the underlying map.
- **Inspect:** ``just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map` shows that the swap of {0, 1} is accepted as a map from (M, 0) to (M, 1) with the values 1, 0, and that the identity is refused for the same two pointed sets, because it does not send the point 0 to the point 1`
- **Acceptance:** `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps`
- **Budget:** 3h

### U11 (T003) — 3h [frontier]
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.5.md
- [ ] T003 Build pointed sets and check that maps preserve the point. Role: leaf. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: the chosen point is part of the object, and a map that moves it is refused. Full text: [records/v1.5.md](records/v1.5.md), section T003. *(after: T002, dzackgarza/cas-dsl#2:T304)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map` prints `1 passed`.
- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps` prints `1 passed`.
- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.
- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 42 registrations, 0 findings`.
- `just test-push` exits 0.

SC-003 for v1.5 requires `docs/releases/v1.5.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.15: Values that a backend keeps follow the lifetime rules
- **Deliverable:** A published revision whose backends pass the scenarios on returned maps, on loss and release, and on the transfer of a finite set or map to another process.
- **Inspect:** ``docs/releases/v1.15.md` shows for X = Fin 2 and Y = Fin 3 a map out of the sum X + Y that was returned by one request and is composed with the two injections in later ones, with the values of both composites; `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k lifetime` prints `5 passed`.`
- **Acceptance:** `just test-ci`
- **Budget:** 2h

### U12 (T012) — 2h [weaker]
Paths: contract.pin, scripts/check_leaf_rules.py, tests/public_contracts/test_core_transport.py, docs/releases/v1.15.md, README.md
- [ ] T012 Adopt the lifetime and transfer rules in all backends. Role: integration. Items: `001.map`, `001.evaluate`, `001.product`, `001.coproduct`. Agent: weaker. Proves: a returned map is used in later requests and is never answered after it was lost. Full text: [records/v1.15.md](records/v1.15.md), section T012. *(after: dzackgarza/lean-cas-dsl-leaves#15:T012, dzackgarza/lean-cas-dsl-leaf-contracts#16:T003)*
  - Acceptance: - `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k lifetime` exits 0 with 5 passed tests.
- `git diff --exit-code HEAD~1 -- backends/ leaves.json` prints nothing after the commit.
- `python3 scripts/check_leaf_rules.py --self-test` prints `leaf rules self-test: 14 cases ok`, and `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 20 registrations, 0 findings`.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.

SC-003 for v1.15 requires `docs/releases/v1.15.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.16: A second engine for finite sets and pointed sets
- **Deliverable:** A backend that computes finite sets, maps, sums, products and pointed sets in GAP, and two further manifests: one that uses it for all of them, and one that divides the operations between Sage and GAP.
- **Inspect:** ``docs/engines/gap-finsets.md` shows the product of {0, 1} and {0, 1, 2} as the engine lists it and as the backend publishes it, with (1, 0) at position 3 in the second list; `cas-peer audit leaves.gap.json` ends with the same summary as `cas-peer audit leaves.json`.`
- **Acceptance:** `just test-ci`
- **Budget:** 6h

### U13 (T004) — 4h [frontier]
Paths: backends/gap_backend.py, leaves.gap.json, tests/public_contracts/test_core_transport.py, docs/engines/gap-finsets.md
- [ ] T004 Bind the finite sets and maps of the GAP package FinSetsForCAP. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `001.product`, `001.coproduct`, `002.cardinality`, `062.pointed-set`, `062.point`, `062.forget`. Agent: frontier. Proves: a second representation of finite sets satisfies the same equations at the same public interface. Full text: [records/v1.16.md](records/v1.16.md), section T004. *(after: T012, dzackgarza/cas-dsl#2:T221)*
  - Acceptance: - `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_cap_nonidentity_map_comparison` prints `1 passed`.
- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k cap` exits 0 with 4 passed tests.
- `python3 scripts/check_leaf_rules.py` exits 0; rule 1 finds no use of another backend.
- `git diff --name-only HEAD~1 -- backends/` prints only `backends/gap_backend.py`.

### U14 (T011) — 2h [weaker]
Paths: leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.16.md, README.md
- [ ] T011 Write the manifests for one engine and for two engines. Role: leaf. Items: `001.map`, `001.product`, `001.coproduct`, `062.pointed-set`. Agent: weaker. Proves: the choice of an engine is data in a manifest and appears in no program. Full text: [records/v1.16.md](records/v1.16.md), section T011. *(after: T004)*
  - Acceptance: - `cas-peer audit leaves.gap.json | tail -1` and `cas-peer audit leaves.mixed.json | tail -1` print `summary: obligations 24  complete 7  partial 17  none 0  cells 68  covered 39  in-progress 0  open 29  undetermined 0  doubly-covered 0`, as for `leaves.json`.
- `python3 -m pytest -q tests/public_contracts/test_core_transport.py::test_manifests_cover_the_same` exits 0.
- `python3 scripts/check_leaf_rules.py --require-peer` exits 0. It reads the three manifests.
- `git diff --exit-code HEAD~1 -- backends/ leaves.json` prints nothing after the commit.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.

SC-003 for v1.16 requires `docs/releases/v1.16.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.17: New constructions on unchanged backends
- **Deliverable:** A published revision in which the diagonal of a pointed set and the category of arrows of pointed sets are computed by both engines without a new claim, handler or line of a backend.
- **Inspect:** ``docs/releases/v1.17.md` shows the square (u, v) from h to k with its four maps, the two equal composites 0 ↦ 0, 1 ↦ 1, and its image under the diagonal functor at 1, computed by Sage and by GAP; `git diff --stat <commit of 091 T010> -- backends/ 'leaves*.json'` prints nothing.`
- **Acceptance:** `just test-ci`
- **Budget:** 2h

### U15 (T005) — 2h [frontier]
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.17.md
- [ ] T005 Check that the existing backends serve the diagonal and the arrow category. Role: leaf. Items: `001.diagonal`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `041.identity-functor`. Agent: frontier. Proves: a derived construction reaches a backend as requests that it already serves. Full text: [records/v1.17.md](records/v1.17.md), section T005. *(after: dzackgarza/lean-cas-dsl-leaves#15:T010, dzackgarza/cas-dsl#2:T223)*
  - Acceptance: - `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_arrow_diagonal_nonidentity_square` exits 0.
- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k "arrow or frozen"` exits 0 with 4 passed tests: the two tests for each of the two manifests.
- `git diff --exit-code HEAD~1 -- backends/ 'leaves*.json' contract.pin` prints nothing after the commit.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.

SC-003 for v1.17 requires `docs/releases/v1.17.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.18a: The published backends of the core
- **Deliverable:** One published revision in which every claim of the three manifests passes its scenarios and the tests of this repository.
- **Inspect:** `open `docs/releases/v1.18.md`; it lists each claim with its region, its engine and the scenarios that reach it.`
- **Acceptance:** `just test-ci`
- **Budget:** 3h

### U16 (T030) — 1h [weaker]
Paths: contract.pin
- [ ] T030 Pin the published contract of the core. Role: integration. Agent: weaker. Proves: the backends and the frozen kernel use one contract revision. Full text: [records/v1.18.md](records/v1.18.md), section T030. *(after: T005, dzackgarza/lean-cas-dsl-leaves#15:T010, dzackgarza/lean-cas-dsl-leaf-contracts#16:T006)*
  - Acceptance: - For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0 with the summary of v1.17.
- `just test-commit` exits 0.

### U17 (T006) — 2h [frontier]
Paths: docs/releases/v1.18.md, README.md
- [ ] T006 Publish the backends of the core with their claims. Role: leaf. Agent: frontier. Proves: what the backends claim is stated exactly and has run on one revision. Full text: [records/v1.18.md](records/v1.18.md), section T006. *(after: T030)*
  - Acceptance: - `python3 -m pytest -q tests` exits 0.
- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0, and `cas-peer run --manifest M` on the directories `core`, `laws`, `rankings` and `frames` below `tests/scenarios` of the contract checkout prints no line that begins with `failed`.
- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.
- `git diff --name-only HEAD~1` lists no file below `backends/` and no manifest.

SC-003 for v1.18a requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.18b: The operations of the independent trial
- **Deliverable:** A published revision that serves the new requests of the construction C17 by added functions, while every older function and claim is unchanged.
- **Inspect:** ``git diff <commit of T006> -- backends/ 'leaves*.json'` shows additions and only the necessary manifest separators on existing lines; `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k post_b` prints only passed tests.`
- **Acceptance:** `just test-ci`
- **Budget:** 5h

### U18 (T031) — 1h [weaker]
Paths: contract.pin
- [ ] T031 Pin the contract with the two independent constructions. Role: integration. Agent: weaker. Proves: the new operations reach the leaves as published pages and in no other way. Full text: [records/v1.18.md](records/v1.18.md), section T031. *(after: T006, dzackgarza/lean-cas-dsl-leaf-contracts#16:T009)*
  - Acceptance: - `cas-peer audit leaves.json` exits 0. Each primitive of C17 has a block whose regions are all `open`, and the state of every older region is that of T006.
- `just test-commit` exits 0.

### U19 (T007) — 4h [weaker]
Paths: backends/sage_backend.py, leaves.json, leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
- [ ] T007 Serve the new requests of the construction C17. Role: leaf. Agent: weaker. Proves: an operation that was unknown when the backends were written is added without a change of an older one. Full text: [records/v1.18.md](records/v1.18.md), section T007. *(after: T031, dzackgarza/cas-dsl#2:T183)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_post_b_new_source_primitives` prints `1 passed`.
- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k post_b` ends with `3 passed` and a number of deselected tests.
- `git diff <commit of T006> -- backends/ 'leaves*.json' | grep -c '^-[^-]'` prints `0`, or the number of lines whose only change is an added comma in a manifest.
- `python3 scripts/check_leaf_rules.py --require-peer` exits 0, and `cas-peer audit M` exits 0 for the three manifests.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.

SC-003 for v1.18b requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

## Milestone v1.18c: The verified final state of the core backends
- **Deliverable:** A fresh clone verifies the unchanged base, the additive publication and its contract pin, with all scenarios passing.
- **Inspect:** `open `docs/releases/v1.18.md`, section "Verification".`
- **Acceptance:** `just test-ci`
- **Budget:** 1h

### U20 (T008) — 1h [weaker]
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
- [ ] T008 Verify the final revision against the one before the trial. Role: leaf. Agent: weaker. Proves: the independent trial changed nothing that existed. Full text: [records/v1.18.md](records/v1.18.md), section T008. *(after: T007, dzackgarza/cas-dsl#2:T184)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_final_tuple_base_and_additions` prints `1 passed`.
- `git diff --name-only HEAD~1` lists the two paths of this task.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.

SC-003 for v1.18c requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.

The workflow runs this additional check from the repository root. The
clone has no local object sharing and the newly written test drives it.

```console
$ trial=$(mktemp -d) && git clone --quiet --no-local "$(git remote get-url origin)" "$trial/leaves" && LEAF_VERIFY_CHECKOUT="$trial/leaves" python3 -m pytest -q tests/public_contracts/test_core_transport.py::test_final_tuple_base_and_additions; echo $?
...
0
```
