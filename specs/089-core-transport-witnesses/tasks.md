# Tasks for core transport witnesses [dzackgarza/lean-cas-dsl-leaves#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `089-core-transport-witnesses`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v1.1: Sage cardinality answers through the public contract
Deliverable: The published Sage backend answers cardinality requests for the six countable named sets through the pinned contract, while the contributor checks refuse violations of the five leaf rules.
Inspect: Run `just conformance` from the source and the compiled package trial in [T009](records/v1.2.md). Require 13 successes and zero mismatches at each installation. Check the manifest, the three compiled files and the refusal cases. Run the rule self-test and the deliberate violation in CONTRIBUTING.md.
Acceptance: just conformance && just test-ci

### Unit U01: T032
Paths: scripts/leaf_rules/tree.py, scripts/leaf_rules/example.py, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 4522
Agent: open-high
- [x] T032 id = "T032"
    order = 0
    prerequisites = []
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Read the files, the manifest and the contract names for the leaf rules. Role: integration. Agent: open-high. Proves: the five rules read one common description of a leaf repository. Full text: [records/v1.1.md](records/v1.1.md), section T032."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, tempfile\nfrom pathlib import Path\nfrom leaf_rules.example import DECLARED_PORTS, FILES, changed_tree\nfrom leaf_rules.tree import Registration, identifiers, read_tree\n\nports = {\"id\": \"a\", \"x\": [{\"id\": \"b\", \"y\": {\"id\": \"c\"}}, {\"name\": \"d\"}], \"z\": [\"e\"]}\nassert sorted(identifiers(ports)) == [\"a\", \"b\", \"c\"]\ntree = changed_tree()\nassert sorted(tree.sources) == [\"backends/alpha.py\", \"backends/beta.py\", \"backends/codec.py\"]\nassert tree.backends == {\"backends/alpha.py\": {\"alpha\"}, \"backends/beta.py\": {\"beta\"}}\nassert tree.registrations == (\n    Registration(\"op.size\", \"obj.set\", \"alpha\"),\n    Registration(\"op.lift#obj\", \"obj.set\", \"beta\"),\n)\nassert tree.declared == {\"op.size\", \"obj.set\", \"op.lift\"}\nassert tree.sources[\"backends/codec.py\"].text == FILES[\"backends/codec.py\"]\nassert tree.sources[\"backends/codec.py\"].syntax.body[0].name == \"number\"\n\ntwo = changed_tree(\"leaves.json\", '\"backends/beta.py\"', '\"backends/alpha.py\"')\nassert two.backends == {\"backends/alpha.py\": {\"alpha\", \"beta\"}}\noption = changed_tree(\"leaves.json\", '[\"backends/beta.py\"]', '[\"-B\", \"backends/beta.py\"]')\nassert option.backends == tree.backends\nfor case, error in [\n    ((\"leaves.json\", \"backends/beta.py\", \"backends/none.py\"), \"the entry beta does not start one file of backends/\"),\n    ((\"leaves.json\", '\"backend\": \"beta\"', '\"backend\": \"gamma\"'), \"a registration names the unknown backend gamma\"),\n    ((\"backends/beta.py\", \"value\", \"x\"), \"'value' does not occur once in backends/beta.py\"),\n]:\n    try:\n        changed_tree(*case)\n    except ValueError as raised:\n        assert str(raised) == error, raised\n    else:\n        raise AssertionError(case)\n\nreal = read_tree(Path(\".\"), DECLARED_PORTS)\nmanifest = json.loads(Path(\"leaves.json\").read_text())\nassert set(real.sources) == {str(path) for path in Path(\"backends\").glob(\"*.py\")}\nassert set().union(*real.backends.values()) == {entry[\"name\"] for entry in manifest[\"backends\"]}\nassert len(real.registrations) == len(manifest[\"registrations\"]) > 0\nassert not {\"backends/wire.py\", \"backends/engine_python.py\"} & set(real.backends)\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U21: T037
Paths: scripts/leaf_rules/tree.py, specs/089-core-transport-witnesses/research.md, specs/089-core-transport-witnesses/debt.md, specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 2860
Agent: standard
- [x] T037 id = "T037"
    order = 1
    prerequisites = ["T032"]
    requirements = ["FR-001", "FR-006", "SC-003"]
    evidence = {"pending": "The native checkpoint repeats the T032 behavior checks and the contribution audit checks DOC001 against the consumer order."}
    goals = []
    description = "Reconcile the superseded T172 dependency in research, keep review progress on issue 11 and retain the exact reader declarations. Role: integration. Full text: [records/v1.1.md](records/v1.1.md), section T037."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, tempfile\nfrom pathlib import Path\nfrom leaf_rules.example import DECLARED_PORTS, FILES, changed_tree\nfrom leaf_rules.tree import Registration, identifiers, read_tree\n\nports = {\"id\": \"a\", \"x\": [{\"id\": \"b\", \"y\": {\"id\": \"c\"}}, {\"name\": \"d\"}], \"z\": [\"e\"]}\nassert sorted(identifiers(ports)) == [\"a\", \"b\", \"c\"]\ntree = changed_tree()\nassert sorted(tree.sources) == [\"backends/alpha.py\", \"backends/beta.py\", \"backends/codec.py\"]\nassert tree.backends == {\"backends/alpha.py\": {\"alpha\"}, \"backends/beta.py\": {\"beta\"}}\nassert tree.registrations == (\n    Registration(\"op.size\", \"obj.set\", \"alpha\"),\n    Registration(\"op.lift#obj\", \"obj.set\", \"beta\"),\n)\nassert tree.declared == {\"op.size\", \"obj.set\", \"op.lift\"}\nassert tree.sources[\"backends/codec.py\"].text == FILES[\"backends/codec.py\"]\nassert tree.sources[\"backends/codec.py\"].syntax.body[0].name == \"number\"\n\ntwo = changed_tree(\"leaves.json\", '\"backends/beta.py\"', '\"backends/alpha.py\"')\nassert two.backends == {\"backends/alpha.py\": {\"alpha\", \"beta\"}}\noption = changed_tree(\"leaves.json\", '[\"backends/beta.py\"]', '[\"-B\", \"backends/beta.py\"]')\nassert option.backends == tree.backends\nfor case, error in [\n    ((\"leaves.json\", \"backends/beta.py\", \"backends/none.py\"), \"the entry beta does not start one file of backends/\"),\n    ((\"leaves.json\", '\"backend\": \"beta\"', '\"backend\": \"gamma\"'), \"a registration names the unknown backend gamma\"),\n    ((\"backends/beta.py\", \"value\", \"x\"), \"'value' does not occur once in backends/beta.py\"),\n]:\n    try:\n        changed_tree(*case)\n    except ValueError as raised:\n        assert str(raised) == error, raised\n    else:\n        raise AssertionError(case)\n\nreal = read_tree(Path(\".\"), DECLARED_PORTS)\nmanifest = json.loads(Path(\"leaves.json\").read_text())\nassert set(real.sources) == {str(path) for path in Path(\"backends\").glob(\"*.py\")}\nassert set().union(*real.backends.values()) == {entry[\"name\"] for entry in manifest[\"backends\"]}\nassert len(real.registrations) == len(manifest[\"registrations\"]) > 0\nassert not {\"backends/wire.py\", \"backends/engine_python.py\"} & set(real.backends)\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```\nCompare the recorded order with cas-dsl 001 T182, T183, T184 and T172 and with local T006, T007 and T008. Check that the original T032 example and declarations are unchanged. Review progress belongs to issue 11."

### Unit U22: T038
Paths: specs/089-core-transport-witnesses/spec.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/checklists/requirements.md, specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 2860
Agent: standard
- [x] T038 id = "T038"
    order = 2
    prerequisites = ["T037"]
    requirements = ["FR-001", "FR-006", "SC-003"]
    evidence = {"pending": "The checkpoint checks the original reader and nested string identifiers. Compare the derived inventory with the record and the consumer order."}
    goals = []
    description = "Give the reader precise identifier semantics, link the qualification order to the consumer and account for the returned units in the derived inventory. Role: integration. Full text: [records/v1.1.md](records/v1.1.md), section T038."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, tempfile\nfrom pathlib import Path\nfrom leaf_rules.example import DECLARED_PORTS, FILES, changed_tree\nfrom leaf_rules.tree import Registration, identifiers, read_tree\n\nports = {\"id\": \"a\", \"x\": [{\"id\": \"b\", \"y\": {\"id\": \"c\"}}, {\"name\": \"d\"}], \"z\": [\"e\"]}\nassert sorted(identifiers(ports)) == [\"a\", \"b\", \"c\"]\nassert list(identifiers({\"id\": [{\"id\": \"inside\"}, {\"id\": 3}]})) == [\"inside\"]\ntree = changed_tree()\nassert sorted(tree.sources) == [\"backends/alpha.py\", \"backends/beta.py\", \"backends/codec.py\"]\nassert tree.backends == {\"backends/alpha.py\": {\"alpha\"}, \"backends/beta.py\": {\"beta\"}}\nassert tree.registrations == (\n    Registration(\"op.size\", \"obj.set\", \"alpha\"),\n    Registration(\"op.lift#obj\", \"obj.set\", \"beta\"),\n)\nassert tree.declared == {\"op.size\", \"obj.set\", \"op.lift\"}\nassert tree.sources[\"backends/codec.py\"].text == FILES[\"backends/codec.py\"]\nassert tree.sources[\"backends/codec.py\"].syntax.body[0].name == \"number\"\n\ntwo = changed_tree(\"leaves.json\", '\"backends/beta.py\"', '\"backends/alpha.py\"')\nassert two.backends == {\"backends/alpha.py\": {\"alpha\", \"beta\"}}\noption = changed_tree(\"leaves.json\", '[\"backends/beta.py\"]', '[\"-B\", \"backends/beta.py\"]')\nassert option.backends == tree.backends\nfor case, error in [\n    ((\"leaves.json\", \"backends/beta.py\", \"backends/none.py\"), \"the entry beta does not start one file of backends/\"),\n    ((\"leaves.json\", '\"backend\": \"beta\"', '\"backend\": \"gamma\"'), \"a registration names the unknown backend gamma\"),\n    ((\"backends/beta.py\", \"value\", \"x\"), \"'value' does not occur once in backends/beta.py\"),\n]:\n    try:\n        changed_tree(*case)\n    except ValueError as raised:\n        assert str(raised) == error, raised\n    else:\n        raise AssertionError(case)\n\nreal = read_tree(Path(\".\"), DECLARED_PORTS)\nmanifest = json.loads(Path(\"leaves.json\").read_text())\nassert set(real.sources) == {str(path) for path in Path(\"backends\").glob(\"*.py\")}\nassert set().union(*real.backends.values()) == {entry[\"name\"] for entry in manifest[\"backends\"]}\nassert len(real.registrations) == len(manifest[\"registrations\"]) > 0\nassert not {\"backends/wire.py\", \"backends/engine_python.py\"} & set(real.backends)\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```\nVerify the T032 prefix and example byte for byte. Follow the checklist links to the qualification order and confirm that the inventory and the record agree with the task document, including the deletion in T037."

### Unit U23: T039
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/spec.md
Budget: 0.5h
Token budget: 2860
Agent: frontier
- [x] T039 id = "T039"
    order = 3
    prerequisites = ["T038"]
    requirements = ["FR-001", "FR-006", "SC-003"]
    evidence = {"pending": "The reader and both returned records name the paths each commit changed. Check the deletion and read-only input separately."}
    goals = []
    description = "Distinguish the deleted file from the input of the qualification link. Role: integration. Agent: frontier. See [records/v1.1.md](records/v1.1.md), section T039."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport subprocess\nfrom pathlib import Path\ndef history(*args):\n    return subprocess.check_output([\"git\", *args], text=True)\nroot = \"specs/089-core-transport-witnesses/\"\ndef record(rev):\n    return history(\"show\", rev + \":\" + root + \"tasks.md\").split(\"### Unit 1: T032\")[1].split(\"\\n### Unit\")[0]\noriginal = record(\"bd32c9d1\")\nassert record(\"aaab410a\") == original\nassert record(\"8489d6ac\") == original.replace(\"- [ ] T032\", \"- [x] T032\")\nfor sha, task in [(\"8489d6ac\", \"T032\"), (\"52848520\", \"T037\"), (\"ac242336\", \"T038\")]:\n    assert history(\"show\", \"-s\", \"--format=%(trailers:key=Spec-Kit-Tasks,valueonly)\", sha).strip() == task\n    text = history(\"show\", sha + \":\" + root + \"tasks.md\")\n    paths = text.split(\": \" + task + \"\\nPaths: \", 1)[1].splitlines()[0].split(\", \")\n    changed = history(\"diff\", \"--name-only\", sha + \"^\", sha).splitlines()\n    assert set(paths) == {p for p in changed if not p.startswith(\"records/timing/\")}\nassert history(\"diff\", \"--diff-filter=D\", \"--name-only\", \"8489d6ac\", \"52848520\").strip() == root + \"debt.md\"\nassert not Path(root + \"debt.md\").exists()\nassert not history(\"diff\", \"52848520\", \"ac242336\", \"--\", root + \"research.md\")\nprint(\"reader paths verified\")\nPY\nreader paths verified\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U02: T033
Paths: scripts/leaf_rules/rule1.py, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 2860
Agent: open-high
- [x] T033 id = "T033"
    order = 4
    prerequisites = ["T032"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Leaf rule 1: no backend uses another backend. Role: integration. Agent: open-high. Proves: a leaf reaches other leaves only through the published interface. Full text: [records/v1.1.md](records/v1.1.md), section T033."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nfrom pathlib import Path\nfrom leaf_rules import rule1\nfrom leaf_rules.example import DECLARED_PORTS, changed_tree\nfrom leaf_rules.tree import read_tree\n\nALPHA, BETA, CODEC = (f\"backends/{name}.py\" for name in (\"alpha\", \"beta\", \"codec\"))\nA, C = \"from codec import number\\n\", \"def number(value):\\n\"\nyes = [f\"rule 1: {ALPHA} uses {BETA}\"]\nhelper = [f\"rule 1: {CODEC} uses {BETA}\"]\ncases = [\n    ((), []),\n    ((ALPHA, A, A + \"import beta\\n\"), yes),\n    ((ALPHA, A, A + \"import os, beta as other\\n\"), yes),\n    ((ALPHA, A, A + \"import beta\\nfrom beta import lift\\n\"), yes),\n    ((ALPHA, A, A + \"from beta import lift\\n\"), yes),\n    ((ALPHA, A, A + \"from backends import beta\\n\"), yes),\n    ((ALPHA, A, A + \"import backends.beta\\n\"), yes),\n    ((ALPHA, \"    return number\", \"    import beta\\n    return number\"), yes),\n    ((ALPHA, A, A + 'import importlib\\nimportlib.import_module(\"beta\")\\n'), yes),\n    ((ALPHA, A, A + 'OTHER = \"/srv/backends/beta.py\"\\n'), yes),\n    ((ALPHA, A, A + 'OTHER = \"the beta function\"\\n'), []),\n    ((ALPHA, A, A + \"import betamax\\nimport alpha\\n\"), []),\n    ((CODEC, C, \"import beta\\n\" + C), helper),\n    ((CODEC, C, \"import alpha\\n\" + C), [f\"rule 1: {CODEC} uses {ALPHA}\"]),\n]\nfor change, expected in cases:\n    assert rule1.findings(changed_tree(*change)) == expected, (change, expected)\n# A helper counts only when a backend uses it, also through another helper.\nfor start, expected in [(A, helper), (\"def number(value):\\n    return value\\n\", [])]:\n    tree = changed_tree(ALPHA, A, start)\n    tree.sources[CODEC] = changed_tree(CODEC, C, \"import beta\\n\" + C).sources[CODEC]\n    assert rule1.findings(tree) == expected, start\ntree = changed_tree(CODEC, C, \"import deep\\n\" + C)\ntree.sources[\"backends/deep.py\"] = changed_tree(CODEC, C, \"import beta, codec\\n\" + C).sources[CODEC]\nassert rule1.findings(tree) == [f\"rule 1: backends/deep.py uses {BETA}\"]\nfor path, old, new, message in rule1.CASES:\n    assert rule1.findings(changed_tree(path, old, new)) == [message]\nassert len(rule1.CASES) == 1\nassert rule1.findings(read_tree(Path(\".\"), DECLARED_PORTS)) == []\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U03: T034
Paths: scripts/leaf_rules/rule2.py, scripts/leaf_rules/rule4.py, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 2860
Agent: open-standard
- [x] T034 id = "T034"
    order = 5
    prerequisites = ["T032"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Leaf rules 2 and 4: declared operations, and no reference to the consumers. Role: integration. Agent: open-standard. Proves: each registration has a published meaning, and a leaf is written without knowledge of the program and the tests that use it. Full text: [records/v1.1.md](records/v1.1.md), section T034."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nfrom pathlib import Path\nfrom leaf_rules import rule2, rule4\nfrom leaf_rules.example import DECLARED_PORTS, changed_tree\nfrom leaf_rules.tree import read_tree\n\nM = \"leaves.json\"\nfirst = '\"operation\": \"op.size\", \"input\": \"obj.set\"'\ncases = [\n    ((), []),\n    ((M, first, '\"operation\": \"op.size\", \"input\": \"obj.bag\"'), [\"obj.bag\"]),\n    ((M, first, '\"operation\": \"op.norm\", \"input\": \"obj.set\"'), [\"op.norm\"]),\n    ((M, first, '\"operation\": \"op.norm\", \"input\": \"obj.bag\"'), [\"obj.bag\", \"op.norm\"]),\n    ((M, first, '\"operation\": \"op.norm\", \"input\": \"op.norm\"'), [\"op.norm\"]),\n    ((M, first, '\"operation\": \"op.size#a#b\", \"input\": \"obj.set#x\"'), []),\n    ((M, \"op.lift#obj\", \"op.lif#obj\"), [\"op.lif#obj\"]),\n    ((M, \"op.lift#obj\", \"op.lift.obj\"), [\"op.lift.obj\"]),\n    ((M, \"op.lift#obj\", \"op\"), [\"op\"]),\n]\nfor change, identifiers in cases:\n    expected = [f\"rule 2: {name} is not declared by the contract\" for name in identifiers]\n    assert rule2.findings(changed_tree(*change)) == expected, (change, expected)\nfor path, old, new, message in rule2.CASES:\n    assert rule2.findings(changed_tree(path, old, new)) == [message]\nassert len(rule2.CASES) == 1\n\nCODEC, C = \"backends/codec.py\", \"def number(value):\\n\"\ncases = [\n    (\"\", []),\n    (\"# CasElaborator\\n\", [(1, \"CasElaborator\")]),\n    ('X = \"../tests/acceptance/a.py\"\\n', [(1, \"tests/acceptance\")]),\n    (\"\\n# tests/core, tests/fixed\\n\", [(2, \"tests/core\"), (2, \"tests/fixed\")]),\n    ('\"\"\"\\ntests/generated\\n\"\"\"\\n', [(2, \"tests/generated\")]),\n    (\"# tests/scenarios, tests/leaf_process.py, tests\\n\", []),\n]\nfor text, found in cases:\n    expected = [f\"rule 4: {CODEC}:{line} names {name}\" for line, name in found]\n    assert rule4.findings(changed_tree(CODEC, C, text + C)) == expected, (text, expected)\nlast = changed_tree(\"backends/beta.py\", \"    return value\\n\", \"    return value  # tests/core\\n\")\nassert rule4.findings(last) == [\"rule 4: backends/beta.py:7 names tests/core\"]\nfor path, old, new, message in rule4.CASES:\n    assert rule4.findings(changed_tree(path, old, new)) == [message]\nassert len(rule4.CASES) == 1\nassert rule4.findings(read_tree(Path(\".\"), DECLARED_PORTS)) == []\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U24: T040
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/spec.md
Budget: 0.5h
Token budget: 2860
Agent: frontier
- [x] T040 id = "T040"
    order = 6
    prerequisites = ["T034"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "The lookup examples and the unchanged T034 acceptance agree."}
    goals = []
    description = "Clarify the declaration lookup and the handler key. Role: integration. Agent: frontier. Proves: declaration lookup and exact handler matching use the intended parts of a name. Full text: [records/v1.1.md](records/v1.1.md), section T040."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, subprocess\nfrom pathlib import Path\nfrom leaf_rules import rule2\nfrom leaf_rules.example import changed_tree\nroot = Path(\"specs/089-core-transport-witnesses\")\ndef check(text):\n    return json.loads(text.split('T034 id = \"T034\"')[1].split('    acceptance = ')[1].splitlines()[0])\noriginal = subprocess.check_output([\"git\", \"show\", \"33a3d499:\" + str(root / \"tasks.md\")], text=True)\nassert check(original) == check((root / \"tasks.md\").read_text())\nassert check(original) == (root / \"records/v1.1.md\").read_text().split(\"## T034:\")[1].split(\"### Accept\\n\")[1].split(\"\\n## \")[0].strip()\nassert rule2.findings(changed_tree()) == []\nassert rule2.findings(changed_tree(\"leaves.json\", \"op.lift#obj\", \"op.lift.obj\")) == [\n    \"rule 2: op.lift.obj is not declared by the contract\"\n]\nprint(\"declaration lookup verified\")\nPY\ndeclaration lookup verified\n$ just test-commit; echo $?\n...\n0\n```"

### Unit 4: T035
Paths: scripts/leaf_rules/rule3.py, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 4522
- [x] T035 id = "T035"
    order = 7
    prerequisites = ["T032"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Leaf rule 3: handlers and registrations agree. Role: integration. Agent: open-high. Proves: a backend answers exactly the operations that the manifest registers for it. Full text: [records/v1.1.md](records/v1.1.md), section T035."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nfrom pathlib import Path\nfrom leaf_rules import rule3\nfrom leaf_rules.example import DECLARED_PORTS, changed_tree\nfrom leaf_rules.tree import read_tree\n\nALPHA, BETA, M = \"backends/alpha.py\", \"backends/beta.py\", \"leaves.json\"\nA, B = '{\"op.size\": size}', '{LIFT + \"#obj\": lift}'\nmore = lambda path, key: f\"rule 3: {path} handles unregistered {key}\"\nless = lambda path, key: f\"rule 3: {path} has no handler for {key}\"\nopen_ = lambda path, line: f\"rule 3: {path}:{line} handler key is not constant\"\ncases = [\n    ((), []),\n    ((ALPHA, A, '{\"op.size\": size, \"op.lift\": size, \"a\": size}'), [more(ALPHA, \"a\"), more(ALPHA, \"op.lift\")]),\n    ((ALPHA, A, \"{}\"), [less(ALPHA, \"op.size\")]),\n    ((ALPHA, A, '{\"op.sizes\": size}'), [more(ALPHA, \"op.sizes\"), less(ALPHA, \"op.size\")]),\n    ((BETA, B, \"{LIFT: lift}\"), [more(BETA, \"op.lift\"), less(BETA, \"op.lift#obj\")]),\n    ((BETA, B, '{\"op.\" + (\"lift\" + \"#obj\"): lift}'), []),\n    ((BETA, 'LIFT = \"op.lift\"', 'STEM = \"op.\"\\nLIFT = STEM + \"lift\"'), []),\n    ((BETA, 'LIFT = \"op.lift\"', 'LIFT = \"op.lift\"\\nLIFT = \"op.size\"'), [open_(BETA, 11)]),\n    ((BETA, 'LIFT = \"op.lift\"', \"LIFT = LIFT\"), [open_(BETA, 10)]),\n    ((BETA, B, \"{\\n    lift(LIFT): lift,\\n}\"), [open_(BETA, 11)]),\n    ((BETA, B, \"{**{LIFT: lift}}\"), [open_(BETA, 10)]),\n    ((BETA, B, \"dict([(LIFT, lift)])\"), [open_(BETA, 10)]),\n    ((BETA, 'serve(\"beta\", \"1\", \"0.1.0\", ' + B + \")\", \"TABLE = \" + B + '\\nserve(\"beta\", \"1\", \"0.1.0\", TABLE)'), []),\n    ((BETA, 'serve(\"beta\"', 'print({\"op.other\": lift})\\nserve(\"beta\"'), []),\n    ((BETA, 'serve(\"beta\", \"1\", \"0.1.0\", ' + B + \")\\n\", \"\"), [less(BETA, \"op.lift#obj\")]),\n    ((M, '\"input\": \"obj.set\", \"backend\": \"alpha\"', '\"input\": \"obj.set\", \"backend\": \"beta\"'),\n     [more(ALPHA, \"op.size\"), less(BETA, \"op.size\")]),\n    ((M, '\"backends/beta.py\"', '\"backends/alpha.py\"'), [less(ALPHA, \"op.lift#obj\")]),\n]\nfor change, expected in cases:\n    found = rule3.findings(changed_tree(*change))\n    assert found == expected, (change, expected, found)\nfor path, old, new, message in rule3.CASES:\n    assert rule3.findings(changed_tree(path, old, new)) == [message]\nassert len(rule3.CASES) == 3\nassert rule3.findings(read_tree(Path(\".\"), DECLARED_PORTS)) == []\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U25: T041
Paths: specs/089-core-transport-witnesses/records/v1.1.md, specs/089-core-transport-witnesses/tasks.md, specs/089-core-transport-witnesses/plan.md, specs/092-closing-category/records/v1.19.md
Budget: 0.5h
Token budget: 2860
Agent: frontier
- [x] T041 id = "T041"
    order = 8
    prerequisites = ["T035"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "The large test keeps both assertions and the handler change matches the two declared paths."}
    goals = []
    description = "Preserve the large subset case and identify the handler changes. Role: integration. Agent: frontier. Proves: the test of the full list retains its original time check and the handler unit has its original scope. Full text: [records/v1.1.md](records/v1.1.md), section T041."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, subprocess\nfrom pathlib import Path\nfrom leaf_rules import rule3\nfrom leaf_rules.example import changed_tree\ndef git(*args):\n    return subprocess.check_output([\"git\", *args], text=True)\nlarge = Path('specs/092-closing-category/records/v1.19.md')\nbefore = git(\"show\", f\"a47ef428:{large}\")\nrequirement = next(x for x in before.splitlines() if \"test_large\" in x)\nactual = next(x for x in large.read_text().splitlines() if \"test_large\" in x)\nassert actual.startswith(requirement) and \"itertools.combinations(range(40), 3)\" in actual\ntask = Path(\"specs/089-core-transport-witnesses/tasks.md\")\ndef unit(document):\n    return document.split(\"### Unit 4: T035\")[1].split(\"### Unit \")[0].strip()\nassert unit(task.read_text()) == unit(git(\"show\", f\"a053e2f:{task}\"))\nfor rev, step in [(\"a47ef428\", \"revise-spec\"), (\"f78a36ca\", \"repair-artifacts\"), (\"a053e2f\", \"execute\")]:\n    body = git(\"show\", \"-s\", \"--format=%B\", rev)\n    assert \"Spec-Kit-Run: 705b4ace\" in body and \"Spec-Kit-Step: git-commit-\" + step in body\n    assert (\"Spec-Kit-Tasks: T035\" in body) == (step == \"execute\")\nauthored = git(\"diff\", \"--name-only\", \"a053e2f^\", \"a053e2f\", \"--\", \".\", \":!records/timing/\").splitlines()\nassert authored == unit(task.read_text()).split(\"Paths: \")[1].splitlines()[0].split(\", \")\nfor path, old, new, message in rule3.CASES:\n    assert rule3.findings(changed_tree(path, old, new)) == [message]\nassert len(rule3.CASES) == 3\nprint(\"large case and handler checks preserved\")\nPY\nlarge case and handler checks preserved\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U05: T036
Paths: scripts/leaf_rules/rule5.py, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 4522
Agent: open-high
- [x] T036 id = "T036"
    order = 9
    prerequisites = ["T032"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Leaf rule 5: values leave a backend only as contract values. Role: integration. Agent: open-high. Proves: two leaves exchange no value outside the contract. Full text: [records/v1.1.md](records/v1.1.md), section T036."
    acceptance = "At the root of the repository:\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nfrom pathlib import Path\nfrom leaf_rules import rule5\nfrom leaf_rules.example import DECLARED_PORTS, changed_tree\nfrom leaf_rules.tree import read_tree\n\nBETA, B = \"backends/beta.py\", \"    return value\\n\"\ncases = [\n    (\"\", []),\n    (\"import socket\", [\"socket\"]),\n    (\"import os, pickle as p\", [\"pickle\"]),\n    (\"from multiprocessing import Pool\", [\"multiprocessing\"]),\n    (\"from multiprocessing.shared_memory import SharedMemory\", [\"multiprocessing\"]),\n    (\"import shelve, pickle\", [\"pickle\", \"shelve\"]),\n    (\"import socketserver, json\", []),\n    (\"socket = value\", []),\n    ('open(\"a\")', []),\n    ('open(\"w\", \"r\")', []),\n    ('open(\"a\", \"rb\")', []),\n    ('open(\"a\", \"w\")', [\"open\"]),\n    ('open(\"a\", mode=\"ab\")', [\"open\"]),\n    ('open(\"a\", \"x\")', [\"open\"]),\n    ('open(\"a\", \"r+\")', [\"open\"]),\n    ('open(\"a\", value)', [\"open\"]),\n    ('import io; io.open(\"a\", \"w\")', [\"open\"]),\n    ('from pathlib import Path; Path(\"a\").open(\"w\")', [\"open\"]),\n    ('from pathlib import Path; Path(\"a\").open()', []),\n    ('from pathlib import Path; Path(\"a\").read_text()', []),\n    ('from pathlib import Path; Path(\"a\").write_text(\"b\")', [\"write_text\"]),\n    ('from pathlib import Path; Path(\"a\").write_bytes(b\"b\")', [\"write_bytes\"]),\n    ('import tempfile; tempfile.NamedTemporaryFile(\"w\").write(\"b\")', []),\n    ('import tempfile; open(tempfile.mkstemp()[1], \"w\")', []),\n    ('import tempfile; name = tempfile.mkdtemp(); path = name + \"/a\"; open(path, \"w\")', []),\n    ('import tempfile; name = tempfile.mkdtemp(); open(\"a\", \"w\")', [\"open\"]),\n    ('from tempfile import mkdtemp; open(mkdtemp() + \"/a\", \"w\")', []),\n    ('from tempfile import mkdtemp as new; open(new() + \"/a\", \"w\")', []),\n]\nfor text, names in cases:\n    expected = [f\"rule 5: {BETA}:7 uses {name}\" for name in names]\n    found = rule5.findings(changed_tree(BETA, B, f\"    {text}\\n{B}\"))\n    assert found == expected, (text, expected, found)\nblock = \"\"\"    import tempfile\n    from pathlib import Path\n    with tempfile.TemporaryDirectory() as directory:\n        file = Path(directory) / \"a\"\n        file.write_text(\"b\")\n        with file.open(\"w\") as stream:\n            stream.write(\"c\")\n    Path(\"a\").write_text(\"d\")\n\"\"\"\nassert rule5.findings(changed_tree(BETA, B, block + B)) == [f\"rule 5: {BETA}:14 uses write_text\"]\nhelper = changed_tree(\"backends/codec.py\", \"def number\", \"import pickle\\n\\n\\ndef number\")\nassert rule5.findings(helper) == [\"rule 5: backends/codec.py:1 uses pickle\"]\nfor path, old, new, message in rule5.CASES:\n    assert rule5.findings(changed_tree(path, old, new)) == [message]\nassert len(rule5.CASES) == 1\nassert rule5.findings(read_tree(Path(\".\"), DECLARED_PORTS)) == []\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit U06: T010
Paths: scripts/check_leaf_rules.py, contract.pin, .gitignore, justfile, CONTRIBUTING.md, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 4522
Agent: frontier
- [x] T010 id = "T010"
    order = 10
    prerequisites = ["T032", "T033", "T034", "T035", "T036"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the five leaf rules at each commit. Role: leaf. Agent: frontier. Proves: a leaf reaches other leaves only through the published interface. Full text: [records/v1.1.md](records/v1.1.md), section T010."
    acceptance = "The first test uses a copy of `scripts/` in a temporary directory, a small contract repository there, and no network.\n```console\n$ PYTHONPATH=scripts python3 - <<'PY'\nimport json, os, shutil, subprocess, sys, tempfile\nfrom pathlib import Path\nfrom leaf_rules.example import DECLARED_PORTS, FILES\n\nALPHA = \"backends/alpha.py\"\n\n\ndef run(root, *arguments):\n    command = [sys.executable, str(root / \"scripts/check_leaf_rules.py\"), *arguments]\n    done = subprocess.run(command, capture_output=True, text=True, cwd=\"/\")\n    return done.returncode, done.stdout, done.stderr\n\n\ndef write(file, text):\n    file.parent.mkdir(parents=True, exist_ok=True)\n    file.write_text(text)\n\n\nok = (0, \"leaf rules: 2 backends, 2 registrations, 0 findings\\n\", \"\")\nwith tempfile.TemporaryDirectory() as directory:\n    root, contract = Path(directory) / \"leaves\", Path(directory) / \"elsewhere\"\n    shutil.copytree(\"scripts\", root / \"scripts\")\n    for name, text in FILES.items():\n        write(root / name, text)\n    write(contract / \"api/declared-ports.json\", DECLARED_PORTS)\n    assert run(root, \"--self-test\") == (0, \"leaf rules self-test: 8 cases ok\\n\", \"\")\n    assert run(root, \"--contract\", str(contract)) == ok, run(root, \"--contract\", str(contract))\n    write(root / ALPHA, FILES[ALPHA].replace(\"import tempfile\\n\", \"import tempfile, pickle, beta\\n\"))\n    expected = f\"rule 1: {ALPHA} uses backends/beta.py\\nrule 5: {ALPHA}:1 uses pickle\\n\"\n    assert run(root, \"--contract\", str(contract)) == (1, expected, \"\")\n    write(root / ALPHA, FILES[ALPHA])\n\n    # The revision in contract.pin, from the cache and then from the checkout beside the repository.\n    write(root / \"contract.pin\", \"0\" * 40 + \"\\n\")\n    cached = root / \".cache/declared-ports\" / (\"0\" * 40 + \".json\")\n    write(cached, DECLARED_PORTS)\n    assert run(root) == ok, run(root)\n    checkout = Path(directory) / \"lean-cas-dsl-leaf-contracts\"\n    git = [\"git\", \"-C\", str(checkout), \"-c\", \"user.name=t\", \"-c\", \"user.email=t@example.org\"]\n    write(checkout / \"api/declared-ports.json\", DECLARED_PORTS)\n    for arguments in ([\"init\", \"-q\"], [\"add\", \".\"], [\"commit\", \"-q\", \"--no-verify\", \"-m\", \"a\"]):\n        subprocess.run([*git, *arguments], check=True)\n    pin = subprocess.run([*git, \"rev-parse\", \"HEAD\"], check=True, capture_output=True, text=True).stdout\n    write(checkout / \"api/declared-ports.json\", \"{}\")\n    assert run(root) == ok, run(root)\n    cached.unlink()\n    write(root / \"contract.pin\", pin)\n    assert run(root) == ok, run(root)\n\n    # A rule that no longer finds its case makes the self-test fail.\n    rule = root / \"scripts/leaf_rules/rule4.py\"\n    write(rule, rule.read_text() + \"\\n\\ndef findings(tree):\\n    return []\\n\")\n    status, output, _ = run(root, \"--self-test\")\n    message = \"rule 4: backends/codec.py:1 names tests/core\"\n    assert (status, output) == (1, f\"leaf rules self-test: expected ['{message}'], found []\\n\")\n\n    # Without the revision at hand the program fetches it once and keeps it.\n    sys.path.insert(0, str(root / \"scripts\"))\n    import check_leaf_rules as program\n\n    assert program.SOURCE == \"https://raw.githubusercontent.com/dzackgarza/lean-cas-dsl-leaf-contracts\"\n    program.SOURCE = (Path(directory) / \"remote\").as_uri()\n    write(Path(directory) / \"remote\" / (\"1\" * 40) / \"api/declared-ports.json\", DECLARED_PORTS)\n    write(root / \"contract.pin\", \"1\" * 40 + \"\\n\")\n    assert program.declared_ports(root, None) == DECLARED_PORTS\n    shutil.rmtree(Path(directory) / \"remote\")\n    assert program.declared_ports(root, None) == DECLARED_PORTS\n    assert run(root) == ok, run(root)\nprint(\"accepted\")\nPY\naccepted\n$ python3 scripts/check_leaf_rules.py --self-test && python3 scripts/check_leaf_rules.py; echo $?\nleaf rules self-test: 8 cases ok\nleaf rules: 11 backends, 115 registrations, 0 findings\n0\n$ echo 'import sage_modules' >> backends/sage_symbolic.py && just test-commit; echo $?\nrule 1: backends/sage_symbolic.py uses backends/sage_modules.py\n...\n1\n$ git checkout backends/sage_symbolic.py && just test-ci; echo $?\n...\n0\n```"

### Unit U07: T009
Paths: leaves.json, backends/sage_backend.py, tests/conformance/**, scripts/package.py, justfile, docs/releases/v1.2.md
Budget: 3h
Token budget: 14571
Agent: frontier
- [x] T009 id = "T009"
    order = 11
    prerequisites = ["T010"]
    requirements = ["FR-006", "SC-003", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Admit the cardinality leaf and check it by requests on the wire. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: a leaf is usable from its published interface alone. Full text: [records/v1.2.md](records/v1.2.md), section T009. Budget: 3h. Token budget: 14571."
    acceptance = "```console\n$ bash -euo pipefail <<'TRIAL'\nengine=${CAS_DOCKER:-}\nif [[ -z $engine ]]; then\n    engine=docker\n    if [[ -x $HOME/bin/docker ]]; then engine=$HOME/bin/docker; fi\nfi\nsocket=/run/user/$(id -u)/docker.sock\nif [[ ! -v DOCKER_HOST && -S $socket ]]; then export DOCKER_HOST=unix://$socket; fi\nsource_dir=${CAS_DOCKER_SOURCE:-$PWD}\n[[ \"$source_dir\" -ef \"$PWD\" ]]\nhost_mount=$(readlink /proc/self/ns/mnt)\ntest -n \"$host_mount\"\n\"$engine\" run --rm -i --volume \"$source_dir:$PWD\" --workdir \"$PWD\" \\\n    --tmpfs \"$PWD/.git\" --tmpfs \"$PWD/.specify\" \\\n    \"${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}\" bash -euo pipefail -s -- \"$host_mount\" <<'PACKAGE'\nimage_mount=$(readlink /proc/self/ns/mnt)\ntest -n \"$image_mount\"\ntest \"$image_mount\" != \"$1\"\ntest -x /sage/.venv/bin/python3\ntest \"$(command -v python3)\" = /sage/.venv/bin/python3\nif [[ -e /tmp/package || -L /tmp/package ]]; then\n    echo 'package trial requires a fresh /tmp/package' >&2\n    exit 1\nfi\nreport=$(just conformance)\nprintf '%s\\n' \"$report\"\ntest \"$(printf '%s\\n' \"$report\" | tail -1)\" = 'conformance 13 cases  ok 13  mismatch 0'\nsummary=$(/sage/.venv/bin/python3 scripts/package.py /tmp/package)\ntest \"$summary\" = 'package 1 manifests, 3 compiled files'\ntest -s /tmp/package/leaves.json\ncmp contract.pin /tmp/package/contract.pin\ntest -s /tmp/package/backends/sage_backend.pyc\ntest -s /tmp/package/backends/wire.pyc\ntest -s /tmp/package/backends/engine_python.pyc\ninventory=$(find /tmp/package -mindepth 1 -printf '%P\\n' | LC_ALL=C sort)\ntest \"$inventory\" = \"$(printf '%s\\n' backends backends/engine_python.pyc backends/sage_backend.pyc backends/wire.pyc contract.pin leaves.json)\"\ntest -z \"$(find /tmp/package -type l -print -quit)\"\nprintf '%s\\n' \"$summary\" \"$inventory\"\nfind /tmp/package -name '*.py' | wc -l\ntest -z \"$(find /tmp/package -name '*.py' -print -quit)\"\nreport=$(python3 tests/conformance/run.py --root /tmp/package)\ntest \"$(printf '%s\\n' \"$report\" | tail -1)\" = 'conformance 13 cases  ok 13  mismatch 0'\nprintf '%s\\n' \"$report\" | tail -1\nPACKAGE\necho \"package trial passed\"\nTRIAL\nok obj.sets.fin(0) = finite(0)\nok obj.sets.fin(1) = finite(1)\nok obj.sets.fin(3) = finite(3)\nok obj.sets.fin(1000003) = finite(1000003)\nok obj.sets.naturals() = aleph0()\nok obj.sets.positive_naturals() = aleph0()\nok obj.sets.primes() = aleph0()\nok obj.sets.integers() = aleph0()\nok obj.sets.rationals() = aleph0()\nok meth.cardinality obj.sets.reals() error\nok meth.cardinality obj.sets.fin(-1) error\nok meth.cardinality obj.sets.fin(3) error\nok meth.unknown obj.sets.fin(3) unsupported\nconformance 13 cases  ok 13  mismatch 0\npackage 1 manifests, 3 compiled files\nbackends\nbackends/engine_python.pyc\nbackends/sage_backend.pyc\nbackends/wire.pyc\ncontract.pin\nleaves.json\n0\nconformance 13 cases  ok 13  mismatch 0\npackage trial passed\n$ python3 scripts/check_leaf_rules.py || exit 1\nleaf rules: 1 backends, 6 registrations, 0 findings\n$ just test-commit; echo $?\n...\n0\n```\n\nStart a fresh container even when the host has Sage. Before any case,\nrefuse an existing `/tmp/package` inside it, including an empty directory\nor a dangling symlink. Never reuse or delete a previous package to pass.\nThe host's temporary directory is outside the trial. The mount namespace must differ from the host's. Only\nthe checkout is mounted as data. Before the source command the image\nmust resolve `python3` to `/sage/.venv/bin/python3`. The ordinary recipe's\ndirect branch therefore runs inside that container. No source run\non the host can satisfy this trial. The package must contain exactly\n`backends/engine_python.pyc`, `backends/sage_backend.pyc` and\n`backends/wire.pyc` as compiled files. The trial checks the packager's\noutput against the full transitive imports of the launched program\nand refuses missing or extra files. Item 5 selects the engine and image once. In a\nsingle fresh `run --rm` container, the private conformance recipe uses\nthe installed Sage Python. That same container compiles the package,\ncounts source files and runs the packaged backend with Sage Python.\nIt mounts only the checkout as data, never a package directory. An\nexisting destination in the image stops the trial. Correct the image\nand rerun in a fresh container.\nCreation, inspection and the second run share that one container. The workflow\nrequires the exact manifest and three compiled files, an unchanged pin, no Python sources and a\nsuccessful run of the same thirteen cases. A missing, empty or failed\ntrial cannot produce the final confirmation.\n\nUnder its own v1.2 heading, `docs/releases/v1.2.md` must identify the\npin and the source and packaged manifests. Give one row per registration.\nThe operation is `meth.cardinality`, the host is `cat.sets` at version 0,\nthe backend is Sage and the requests concern objects only. Claim no\naction on arrows. List Fin at 0, 1, 3 and 1000003, the naturals, positive\nnaturals, primes, integers and rationals. For each region give its\ncase, both commands and the actual replies. Include the three errors\nand the unsupported request. State open and in-progress regions separately.\n\nThe repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.\n\nT009 is the last and only task of v1.2. The workflow requires exit\nstatus 0 from `just test-commit` on the candidate. At its native push\nstep the workflow must run `just test-push` on the outgoing commit,\nrequire exit status 0 and retain the result. On that revision the push\nhook must run all thirteen conformance cases and report\n`conformance 13 cases  ok 13  mismatch 0`. A skipped or failed case\nprevents publication. Preserve the output with the release evidence.\n\nAfter the native checks and push succeed, the T009 publisher posts the\nfull release commit, a link to its release document and the observed\nsource, package, rules and hook results on [issue 11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11).\nThe post belongs to convergence because only the workflow creates the\ncommit.\n\nSC-003 for v1.2 requires `docs/releases/v1.2.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

## Milestone v1.1a: Sage package with only imported helpers
Deliverable: The installed Sage backend answers the same thirteen requests as the source. A filename in a string cannot add an unimported script to the package.
Inspect: Run `just test-file tests/conformance/test_cardinality.py test_package_uses_only_reachable_helpers`. Inspect the inventory and both trial summaries in the T043 acceptance output.
Acceptance: just conformance && just test-ci

### Unit U27: T043
Paths: scripts/package.py, tests/conformance/test_cardinality.py, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/plan.json, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 4522
Agent: frontier
- [x] T043 id = "T043"
    order = 12
    prerequisites = ["T009"]
    requirements = ["FR-006", "SC-003", "SC-001"]
    evidence = {"pending": "The selected test fails for the previous package reader and passes with the correction. Repeat the T009 source and installed trials, including the exact file inventory, at this commit."}
    goals = []
    description = "Restrict the Sage package to the local imports of the manifest entry points. Resolve review 633 F1 and F2 in [T009](records/v1.2.md) using only the standard library. Test a cyclic chain of imports and an unused script named in a string. Role: leaf. Agent: frontier. Budget: 0.5h. Token budget: 4522. The [measured Python command and fixture](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-8125408680) in ai-review-ci 003 T001 supplies the comparison."
    acceptance = "```console\n$ just test-file tests/conformance/test_cardinality.py test_package_uses_only_reachable_helpers >/dev/null && echo \"import closure passed\"\nimport closure passed\n$ bash -euo pipefail <<'TRIAL'\nengine=${CAS_DOCKER:-}\nif [[ -z $engine ]]; then\n    engine=docker\n    if [[ -x $HOME/bin/docker ]]; then engine=$HOME/bin/docker; fi\nfi\nsocket=/run/user/$(id -u)/docker.sock\nif [[ ! -v DOCKER_HOST && -S $socket ]]; then export DOCKER_HOST=unix://$socket; fi\nsource_dir=${CAS_DOCKER_SOURCE:-$PWD}\n[[ \"$source_dir\" -ef \"$PWD\" ]]\nhost_mount=$(readlink /proc/self/ns/mnt)\ntest -n \"$host_mount\"\n\"$engine\" run --rm -i --volume \"$source_dir:$PWD\" --workdir \"$PWD\" \\\n    --tmpfs \"$PWD/.git\" --tmpfs \"$PWD/.specify\" \\\n    \"${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}\" bash -euo pipefail -s -- \"$host_mount\" <<'PACKAGE'\nimage_mount=$(readlink /proc/self/ns/mnt)\ntest -n \"$image_mount\"\ntest \"$image_mount\" != \"$1\"\ntest -x /sage/.venv/bin/python3\ntest \"$(command -v python3)\" = /sage/.venv/bin/python3\nif [[ -e /tmp/package || -L /tmp/package ]]; then\n    echo 'package trial requires a fresh /tmp/package' >&2\n    exit 1\nfi\nreport=$(just conformance)\nprintf '%s\\n' \"$report\"\ntest \"$(printf '%s\\n' \"$report\" | tail -1)\" = 'conformance 13 cases  ok 13  mismatch 0'\nsummary=$(/sage/.venv/bin/python3 scripts/package.py /tmp/package)\ntest \"$summary\" = 'package 1 manifests, 3 compiled files'\ntest -s /tmp/package/leaves.json\ncmp contract.pin /tmp/package/contract.pin\ntest -s /tmp/package/backends/sage_backend.pyc\ntest -s /tmp/package/backends/wire.pyc\ntest -s /tmp/package/backends/engine_python.pyc\ninventory=$(find /tmp/package -mindepth 1 -printf '%P\\n' | LC_ALL=C sort)\ntest \"$inventory\" = \"$(printf '%s\\n' backends backends/engine_python.pyc backends/sage_backend.pyc backends/wire.pyc contract.pin leaves.json)\"\ntest -z \"$(find /tmp/package -type l -print -quit)\"\nprintf '%s\\n' \"$summary\" \"$inventory\"\nfind /tmp/package -name '*.py' | wc -l\ntest -z \"$(find /tmp/package -name '*.py' -print -quit)\"\nreport=$(python3 tests/conformance/run.py --root /tmp/package)\ntest \"$(printf '%s\\n' \"$report\" | tail -1)\" = 'conformance 13 cases  ok 13  mismatch 0'\nprintf '%s\\n' \"$report\" | tail -1\nPACKAGE\necho \"package trial passed\"\nTRIAL\nok obj.sets.fin(0) = finite(0)\nok obj.sets.fin(1) = finite(1)\nok obj.sets.fin(3) = finite(3)\nok obj.sets.fin(1000003) = finite(1000003)\nok obj.sets.naturals() = aleph0()\nok obj.sets.positive_naturals() = aleph0()\nok obj.sets.primes() = aleph0()\nok obj.sets.integers() = aleph0()\nok obj.sets.rationals() = aleph0()\nok meth.cardinality obj.sets.reals() error\nok meth.cardinality obj.sets.fin(-1) error\nok meth.cardinality obj.sets.fin(3) error\nok meth.unknown obj.sets.fin(3) unsupported\nconformance 13 cases  ok 13  mismatch 0\npackage 1 manifests, 3 compiled files\nbackends\nbackends/engine_python.pyc\nbackends/sage_backend.pyc\nbackends/wire.pyc\ncontract.pin\nleaves.json\n0\nconformance 13 cases  ok 13  mismatch 0\npackage trial passed\n$ python3 scripts/check_leaf_rules.py || exit 1\nleaf rules: 1 backends, 6 registrations, 0 findings\n$ just test-commit; echo $?\n...\n0\n```\n\nStart a fresh container even when the host has Sage. Before any case,\nrefuse an existing `/tmp/package` inside it, including an empty directory\nor a dangling symlink. Never reuse or delete a previous package to pass.\nThe host's temporary directory is outside the trial. The mount namespace must differ from the host's. Only\nthe checkout is mounted as data. Before the source command the image\nmust resolve `python3` to `/sage/.venv/bin/python3`. The ordinary recipe's\ndirect branch therefore runs inside that container. No source run\non the host can satisfy this trial. The package must contain exactly\n`backends/engine_python.pyc`, `backends/sage_backend.pyc` and\n`backends/wire.pyc` as compiled files. The trial checks the packager's\noutput against the full transitive imports of the launched program\nand refuses missing or extra files. Item 5 selects the engine and image once. In a\nsingle fresh `run --rm` container, the private conformance recipe uses\nthe installed Sage Python. That same container compiles the package,\ncounts source files and runs the packaged backend with Sage Python.\nIt mounts only the checkout as data, never a package directory. An\nexisting destination in the image stops the trial. Correct the image\nand rerun in a fresh container.\nCreation, inspection and the second run share that one container. The workflow\nrequires the exact manifest and three compiled files, an unchanged pin, no Python sources and a\nsuccessful run of the same thirteen cases. A missing, empty or failed\ntrial cannot produce the final confirmation.\n\nUnder its own v1.2 heading, `docs/releases/v1.2.md` must identify the\npin and the source and packaged manifests. Give one row per registration.\nThe operation is `meth.cardinality`, the host is `cat.sets` at version 0,\nthe backend is Sage and the requests concern objects only. Claim no\naction on arrows. List Fin at 0, 1, 3 and 1000003, the naturals, positive\nnaturals, primes, integers and rationals. For each region give its\ncase, both commands and the actual replies. Include the three errors\nand the unsupported request. State open and in-progress regions separately.\n\nThe repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.\n\nT009 is the last and only task of v1.2. The workflow requires exit\nstatus 0 from `just test-commit` on the candidate. At its native push\nstep the workflow must run `just test-push` on the outgoing commit,\nrequire exit status 0 and retain the result. On that revision the push\nhook must run all thirteen conformance cases and report\n`conformance 13 cases  ok 13  mismatch 0`. A skipped or failed case\nprevents publication. Preserve the output with the release evidence.\n\nAfter the native checks and push succeed, the T009 publisher posts the\nfull release commit, a link to its release document and the observed\nsource, package, rules and hook results on [issue 11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11).\nThe post belongs to convergence because only the workflow creates the\ncommit.\n\nSC-003 for v1.2 requires `docs/releases/v1.2.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

## Milestone v1.1b: Observed trials of the cardinality release
Deliverable: The release identifies the two tested revisions, the thirteen replies at each installation and the evidence for the native checks.
Inspect: Compare the source and installed columns with both linked results on #11. Check the pin, inventory and refusal cases.
Acceptance: just conformance && just test-ci

### Unit U28: T044
Paths: docs/releases/v1.2.md, specs/089-core-transport-witnesses/plan.json, specs/089-core-transport-witnesses/plan.md, specs/089-core-transport-witnesses/tasks.md
Budget: 0.5h
Token budget: 2057
Agent: frontier
- [x] T044 id = "T044"
    order = 13
    prerequisites = ["T043"]
    requirements = ["FR-006", "SC-003", "SC-001"]
    evidence = {"pending": "Compare the two result columns with the release and repeat trial logs. Verify the two commit and issue links and the source, installation, package and hook results."}
    goals = []
    description = "Identify both observed installations and the native check results in [the release](../../docs/releases/v1.2.md). Resolve decision 651 F1 by linking the actual revisions and results at #11. Keep the thirteen request rows and limits of the claim. Role: correction. Agent: frontier. The [measured 003 T011](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-8125408680) supplies a comparison for one command with exact arguments and a small fixed output check."
    acceptance = "```console\n$ bash -eu <<'EVIDENCE'\nrelease=docs/releases/v1.2.md\nfor rev in daf51ffc60842f2c9bd45ffef0cf8b2fceae9e44 75812d9df6d3fcd7c7643d2914fbd9ba461cffe3; do\n    git merge-base --is-ancestor \"$rev\" HEAD\n    grep -Fq \"https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/$rev)\" \"$release\"\ndone\nfor ref in 8190223134 8212130926; do\n    grep -Fq \"https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11#issuecomment-$ref)\" \"$release\"\ndone\nfor host in Source Installed; do\n    grep -Fxq \"| $host | \\`conformance 13 cases  ok 13  mismatch 0\\` |\" \"$release\"\ndone\ngrep -Fq 'package 1 manifests, 3 compiled files' \"$release\"\ngrep -Fq 'leaf rules: 1 backends, 6 registrations, 0 findings' \"$release\"\ngrep -Fq 'Native commit and push | Both exited 0' \"$release\"\necho \"release and repeat trial identified\"\nEVIDENCE\nrelease and repeat trial identified\n```"

## Milestone v1.4a: Finite and pointed sets with their maps in Sage
Deliverable: Sage computes finite sets, pointed sets, their maps, composition, sums and products. Returned universal maps work in later requests, and maps of pointed sets preserve the chosen point.
Inspect: Run finite-map composition, selected sum and product continuations, and pointed-swap cases in tests/public_contracts/test_core_transport.py. Compare the returned maps and their values with the stated finite examples.
Acceptance: just test-ci

### Unit U08: T013
Paths: contract.pin, backends/sage_backend.py, tests/leaf_process.py, tests/conformance/cardinality.json, tests/conformance/run.py
Budget: 2h
Agent: frontier
- [ ] T013 id = "T013"
    order = 14
    prerequisites = ["T009", "dzackgarza/lean-cas-dsl-leaves#10:T002", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T010"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Speak the published protocol with the cardinality backend. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: the same thirteen answers are given after a change of the protocol. Before backend work in milestone v1.4a, the integrator verifies the held suite with scripts/check_sealed_inputs.py and records its receipt. Required test commits from dzackgarza/cas-dsl#2: T013 uses T303; T003 uses T304. Full text: [records/v1.4.md](records/v1.4.md), section T013."
    acceptance = "- `just conformance` prints the lines of milestone v1.2 with the same values, except the line of the replaced case, and ends with `conformance 13 cases  ok 13  mismatch 0`.\n- `grep -c 'method_invocation' backends/sage_backend.py` prints `0`.\n- `cas-peer run` of the contract checkout, with `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `\"status\":\"ok\"`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 6 registrations, 0 findings`."

### Unit U09: T001
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, tests/focus.tsv, docs/releases/v1.4a.md
Budget: 3h
Agent: frontier
- [ ] T001 id = "T001"
    order = 15
    prerequisites = ["T013"]
    requirements = ["FR-001", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Compute with finite sets and arbitrary maps between them. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `002.iso`, `002.cardinality`, `005.cardinality`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`. Agent: frontier. Proves: a map that the backend returned can be composed, evaluated and compared like any other. Full text: [records/v1.4.md](records/v1.4.md), section T001."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_map_composition` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.\n- `just conformance` ends with `conformance 13 cases  ok 13  mismatch 0`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 22 registrations, 0 findings`.\n- `cas-peer run` of the contract checkout, with the scenario `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `\"status\":\"ok\"`.\n\nSC-003 for v1.4a requires `docs/releases/v1.4a.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

### Unit U10: T002
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.4b.md
Budget: 3h
Agent: frontier
- [ ] T002 id = "T002"
    order = 16
    prerequisites = ["T001"]
    requirements = ["FR-001", "FR-003", "FR-004", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Compute sums and products with their universal maps. Role: leaf. Items: `001.terminal`, `001.product`, `001.coproduct`, `001.compose`, `001.equal-maps`, `002.cardinality`, `062.coslice-forget`. Agent: frontier. Proves: injections, projections and universal maps are values that later requests use. Full text: [records/v1.4.md](records/v1.4.md), section T002."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_copair_returned_map` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 37 registrations, 0 findings`.\n- `cas-peer run` of the contract checkout, with each of the four files in `tests/scenarios/core/` and the command of the manifest, prints `\"status\":\"ok\"`.\n- `just test-push` exits 0.\n\nSC-003 for v1.4b requires `docs/releases/v1.4b.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

### Unit U11: T003
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.5.md
Budget: 3h
Agent: frontier
- [ ] T003 id = "T003"
    order = 17
    prerequisites = ["T002"]
    requirements = ["FR-001", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Build pointed sets and check that maps preserve the point. Role: leaf. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: the chosen point is part of the object, and a map that moves it is refused. Full text: [records/v1.5.md](records/v1.5.md), section T003."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 42 registrations, 0 findings`.\n- `just test-push` exits 0.\n\nSC-003 for v1.5 requires `docs/releases/v1.5.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

## Milestone v1.16: A second engine for finite sets and pointed sets
Deliverable: A backend that computes finite sets, maps, sums, products and pointed sets in GAP, and two further manifests: one that uses it for all of them, and one that divides the operations between Sage and GAP.
Inspect: `docs/engines/gap-finsets.md` shows the product of {0, 1} and {0, 1, 2} as the engine lists it and as the backend publishes it, with (1, 0) at position 3 in the second list; `cas-peer audit leaves.gap.json` ends with the same summary as `cas-peer audit leaves.json`.
Acceptance: just test-ci

### Unit U13: T004
Paths: backends/gap_backend.py, leaves.gap.json, tests/public_contracts/test_core_transport.py, docs/engines/gap-finsets.md, tests/focus.tsv
Budget: 4h
Agent: frontier
- [ ] T004 id = "T004"
    order = 18
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#15:T032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Bind the finite sets and maps of the GAP package FinSetsForCAP. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `001.product`, `001.coproduct`, `002.cardinality`, `062.pointed-set`, `062.point`, `062.forget`. Agent: frontier. Proves: a second representation of finite sets satisfies the same equations at the same public interface. Before backend work in milestone v1.16, the integrator verifies the held suite and records its receipt. Required test commits from dzackgarza/cas-dsl#2: T004 uses T221. Full text: [records/v1.16.md](records/v1.16.md), section T004."
    acceptance = "- `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_cap_nonidentity_map_comparison` prints `1 passed`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k cap` exits 0 with 4 passed tests.\n- `python3 scripts/check_leaf_rules.py` exits 0; rule 1 finds no use of another backend.\n- `git diff --name-only HEAD~1 -- backends/` prints only `backends/gap_backend.py`."

### Unit U14: T011
Paths: leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.16.md, README.md
Budget: 2h
Agent: weaker
- [ ] T011 id = "T011"
    order = 19
    prerequisites = ["T004"]
    requirements = ["FR-004", "SC-002", "SC-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the manifests for one engine and for two engines. Role: leaf. Items: `001.map`, `001.product`, `001.coproduct`, `062.pointed-set`. Agent: weaker. Proves: the choice of an engine is data in a manifest and appears in no program. Full text: [records/v1.16.md](records/v1.16.md), section T011."
    acceptance = "- `cas-peer audit leaves.gap.json | tail -1` and `cas-peer audit leaves.mixed.json | tail -1` print `summary: obligations 24  complete 7  partial 17  none 0  cells 68  covered 39  in-progress 0  open 29  undetermined 0  doubly-covered 0`, as for `leaves.json`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py::test_manifests_cover_the_same` exits 0.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0. It reads the three manifests.\n- `git diff --exit-code HEAD~1 -- backends/ leaves.json` prints nothing after the commit.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n\nSC-003 for v1.16 requires `docs/releases/v1.16.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

## Milestone v1.18a: The core backends serve derived constructions with verified claims
Deliverable: The Sage, GAP and mixed manifests serve the core and its derived constructions through unchanged backends. Every claim and region in the published release has a passing scenario.
Inspect: Read docs/releases/v1.17.md for the diagonal and arrow constructions, then docs/releases/v1.18.md for every claimed region and its exercised scenario.
Acceptance: just test-ci

### Unit U15: T005
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.17.md
Budget: 2h
Agent: frontier
- [ ] T005 id = "T005"
    order = 20
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#15:T010"]
    requirements = ["FR-005", "FR-006", "SC-002", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Check that the existing backends serve the diagonal and the arrow category. Role: leaf. Items: `001.diagonal`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `041.identity-functor`. Agent: frontier. Proves: a derived construction reaches a backend as requests that it already serves. Before backend work in milestone v1.18a, the integrator verifies the held suite and records its receipt. Required test commits from dzackgarza/cas-dsl#2: T005 uses T223. Full text: [records/v1.17.md](records/v1.17.md), section T005."
    acceptance = "- `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_arrow_diagonal_nonidentity_square` exits 0.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k \"arrow or frozen\"` exits 0 with 4 passed tests: the two tests for each of the two manifests.\n- `git diff --exit-code HEAD~1 -- backends/ 'leaves*.json' contract.pin` prints nothing after the commit.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n\nSC-003 for v1.17 requires `docs/releases/v1.17.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

### Unit U16: T030
Paths: contract.pin
Budget: 0.5h
Agent: weaker
- [ ] T030 id = "T030"
    order = 21
    prerequisites = ["T005", "dzackgarza/lean-cas-dsl-leaves#15:T010", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T006"]
    requirements = ["FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the published contract of the core. Role: integration. Agent: weaker. Proves: the backends and the frozen kernel use one contract revision. Full text: [records/v1.18.md](records/v1.18.md), section T030. Budget: 0.5h."
    acceptance = "- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0 with the summary of v1.17.\n- `just test-commit` exits 0."

### Unit U17: T006
Paths: docs/releases/v1.18.md, README.md
Budget: 2h
Agent: frontier
- [ ] T006 id = "T006"
    order = 22
    prerequisites = ["T030"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Publish the backends of the core with their claims. Role: leaf. Agent: frontier. Proves: what the backends claim is stated exactly and has run on one revision. Full text: [records/v1.18.md](records/v1.18.md), section T006."
    acceptance = "- `python3 -m pytest -q tests` exits 0.\n- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0, and `cas-peer run --manifest M` on the directories `core`, `laws`, `rankings` and `frames` below `tests/scenarios` of the contract checkout prints no line that begins with `failed`.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n- `git diff --name-only HEAD~1` lists no file below `backends/` and no manifest.\n\nSC-003 for v1.18a requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

## Milestone v1.18b: New operations preserve the verified core backends
Deliverable: The backends answer the independent C17 requests by additions while retaining every earlier function, claim and published contract obligation. A fresh checkout verifies the candidate tuple before the independent trial.
Inspect: Compare the T006 and T007 revisions of backends and manifests, then read the Verification section of docs/releases/v1.18.md and the fresh checkout result.
Acceptance: just test-ci

### Unit U18: T031
Paths: contract.pin
Budget: 0.5h
Agent: weaker
- [ ] T031 id = "T031"
    order = 23
    prerequisites = ["T006", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T009"]
    requirements = ["FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract with the two independent constructions. Role: integration. Agent: weaker. Proves: the new operations reach the leaves as published pages and in no other way. Before backend work in milestone v1.18b, the integrator verifies the held suite and records its receipt. Required test commits from dzackgarza/cas-dsl#2: T007 uses T183. Full text: [records/v1.18.md](records/v1.18.md), section T031. Budget: 0.5h."
    acceptance = "- `cas-peer audit leaves.json` exits 0. Each primitive of C17 has a block whose regions are all `open`, and the state of every older region is that of T006.\n- `just test-commit` exits 0."

### Unit U19: T007
Paths: backends/sage_backend.py, leaves.json, leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
Budget: 4h
Agent: weaker
- [ ] T007 id = "T007"
    order = 24
    prerequisites = ["T031"]
    requirements = ["FR-005", "FR-006", "FR-007", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Serve the new requests of the construction C17. Role: leaf. Agent: weaker. Proves: an operation that was unknown when the backends were written is added without a change of an older one. Full text: [records/v1.18.md](records/v1.18.md), section T007."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_post_b_new_source_primitives` prints `1 passed`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k post_b` ends with `3 passed` and a number of deselected tests.\n- `git diff <commit of T006> -- backends/ 'leaves*.json' | grep -c '^-[^-]'` prints `0`, or the number of lines whose only change is an added comma in a manifest.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0, and `cas-peer audit M` exits 0 for the three manifests.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n\nSC-003 for v1.18b requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases."

### Unit U20: T008
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
Budget: 1h
Agent: weaker
- [ ] T008 id = "T008"
    order = 25
    prerequisites = ["T007"]
    requirements = ["FR-008", "SC-004", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Verify the candidate revision against the published core. Role: leaf. Agent: weaker. Proves: the additive candidate preserves the published core before the independent trial. Full text: [records/v1.18.md](records/v1.18.md), section T008."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_candidate_tuple_base_and_additions` prints `1 passed`.\n- `git diff --name-only HEAD~1` lists the two paths of this task.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n\nSC-003 for v1.18c requires `docs/releases/v1.18.md` to agree with the manifests and the run output on this exact revision. Each claimed region must have a successful exercise. Reject missing, skipped, failed or stale evidence. Link the release revision, document and results at #11. Retain earlier releases.\n\nThe workflow runs this additional check from the repository root. The\nclone has no local object sharing and the newly written test drives it.\n\n```console\n$ trial=$(mktemp -d) && git clone --quiet --no-local \"$(git remote get-url origin)\" \"$trial/leaves\" && LEAF_VERIFY_CHECKOUT=\"$trial/leaves\" python3 -m pytest -q tests/public_contracts/test_core_transport.py::test_candidate_tuple_base_and_additions; echo $?\n...\n0\n```"

### Unit U26: T042
Paths: justfile, .github/workflows/ci.yml, scripts/ci_summary.py, tests/ci/**, README.md
Budget: 2h
Agent: weaker
- [ ] T042 id = "T042"
    order = 26
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#10:T001", "dzackgarza/lean-cas-dsl-leaves#10:T002", "T008"]
    requirements = ["FR-101", "FR-102", "FR-104", "FR-106", "SC-101", "SC-102"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Run the real engines in CI with the same commands as at the desk. Role: integration. Agent: weaker. Proves: a wrong backend cannot pass CI, and CI does not claim more than it checked. Full text: [the original record](../000-feedback-loop/records/v1.18.md), section T004. This is the original issue #10 T004 obligation, moved here as T042."
    acceptance = "- `python3 -m pytest -q tests/ci` ends with `4 passed`.\n- `just test-ci` exits 0, and its table has six rows with 0 failures and a positive number of cases in each.\n- After the push, `gh run list --commit \"$(git rev-parse HEAD)\" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`."

<!-- itree-task-document:v1:end -->
