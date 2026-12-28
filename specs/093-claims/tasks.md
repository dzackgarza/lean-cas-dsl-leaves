# Tasks for [claims of the native backends](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/17)

The tasks below are the authority for the work of this feature. The first list was rendered from the records in [records/](records/), which hold the full text of each task. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v1.11a: The published claim language is pinned
Deliverable: The leaves conform to the contract revision that publishes the operations with their regions, so that the statements about partial claims can be written against it.
Inspect: `api/obligations/046.nth.md` in the contract checkout `.cache/contract/<revision>` states the element at a position in plain words, with its laws and its regions; `just conformance` ends with the line that it had before the pin changed.
Acceptance: just test-ci

### Unit 1: T004
Paths: contract.pin
Budget: 0.5h
- [ ] T004 id = "T004"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#18:T005", "dzackgarza/lean-cas-dsl-leaves#15:T008"]
    requirements = ["FR-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract revision with obligations and regions. Role: integration. Agent: weaker. Proves: kernel, tests and leaves read one contract revision. Full text: [records/v1.11.md](records/v1.11.md), section T004."
    acceptance = "- `just conformance` ends with `mismatch 0`.\n- `just test-push` exits 0 on the outgoing commit, and `just test-ci` exits 0."

## Milestone v1.11b: The manifest states regions
Deliverable: A manifest that states for each operation the region on which Sage computes it, with programs that also answer for residues, for the first elements of an enumerated set and for coordinates over every coefficient ring.
Inspect: `cas-peer audit leaves.json` lists all 22 operations of the interface and ends with `summary: obligations 22  complete 5  partial 17  none 0  cells 66  covered 37  in-progress 0  open 29  undetermined 0  doubly-covered 0`: positions, initial segments, coordinates and modules given by an action are served for every object, and the other 17 operations for finite sets only; `python3 -m pytest -q tests/conformance/test_residues.py` checks that position 7 of (ℤ/5)³ holds (0, 1, 2).
Acceptance: just test-ci

### Unit 2: T001
Paths: backends/sage_sets.py, backends/sage_modules.py, backends/sage_backend.py, leaves.json, tests/conformance/test_residues.py
Budget: 3h
- [ ] T001 id = "T001"
    order = 1
    prerequisites = ["T004", "dzackgarza/cas-dsl#2:T311"]
    requirements = ["FR-004", "FR-005"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute with residues, initial segments and coordinates over every ring. Role: leaf. Items: `046.nth`, `046.rank`, `046.initial-segment`, `054.coordinates`, `025.from-action`, `002.cardinality`. Agent: frontier. Proves: a program answers for every object of a region before the region is claimed. Full text: [records/v1.11.md](records/v1.11.md), section T001."
    acceptance = "- `just test-file backends/sage_sets.py tests/conformance/test_residues.py::test_scenarios` prints `1 passed`.\n- `python3 -m pytest -q tests/conformance/test_residues.py` prints `5 passed`.\n- `python3 -m pytest -q tests/conformance tests/public_contracts/test_core_transport.py` exits 0.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 4 backends, 76 registrations, 0 findings`."

### Unit 3: T002
Paths: leaves.json, scripts/check_leaf_rules.py, tests/conformance/run.py, tests/conformance/test_manifest.py, tests/conformance/test_rankings.py, tests/conformance/test_owner_rule.py, tests/conformance/data/leaves-format-2.json, justfile, CONTRIBUTING.md, README.md, docs/releases/v1.11.md
Budget: 3h
- [ ] T002 id = "T002"
    order = 2
    prerequisites = ["T001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-007", "FR-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State what the programs compute as claims and publish the manifest. Role: leaf. Items: `046.nth`, `046.rank`, `046.initial-segment`, `054.coordinates`, `025.from-action`, `002.cardinality`, `001.product`, `001.coproduct`, `062.pointed-set`. Agent: frontier. Proves: a leaf states its region in published words and needs no change of a program for it. Full text: [records/v1.11.md](records/v1.11.md), section T002."
    acceptance = "- `cas-peer audit leaves.json | tail -1` prints `summary: obligations 22  complete 5  partial 17  none 0  cells 66  covered 37  in-progress 0  open 29  undetermined 0  doubly-covered 0`.\n- `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws | grep -c '^failed'` prints `0`.\n- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 26 claims, 13 registrations, 0 findings`, and `python3 scripts/check_leaf_rules.py --self-test` prints `leaf rules self-test: 12 cases ok`.\n- `just conformance` ends with `conformance 13 cases  ok 13  mismatch 0`.\n- `python3 -m pytest -q tests/conformance tests/public_contracts/test_core_transport.py` exits 0.\n- `git diff --name-only HEAD~1 -- backends/` prints nothing after the commit.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.12a: The contract with answers for parallel functors
Deliverable: A published revision whose present programs conform to the contract that shows pairs of parallel functors and asks for answers.
Inspect: `cas-peer manifest leaves.json` admits the unchanged manifest; `grep -A 8 '^pair.associative_algebras.modules_total' .cache/contract/$(cat contract.pin)/api/routes/cat.associative_algebras.txt` prints the question that part b answers: is the module of an algebra A over R the module over R or the module over A?
Acceptance: just test-ci

### Unit 4: T005
Paths: contract.pin
Budget: 0.5h
- [ ] T005 id = "T005"
    order = 3
    prerequisites = ["T002", "dzackgarza/lean-cas-dsl-leaf-contracts#18:T009"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract with parallel functors. Role: integration. Agent: weaker. Proves: the old claims stay true under the new contract. Full text: [records/v1.12.md](records/v1.12.md), section T005."
    acceptance = "- `cas-peer audit leaves.json | tail -1` prints `summary: obligations 24  complete 5  partial 17  none 2  cells 68  covered 37  in-progress 0  open 31  undetermined 0  doubly-covered 0`. The two new obligations are not claimed.\n- `python3 -m pytest -q tests/conformance tests/public_contracts/test_core_transport.py` exits 0.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.12b: The two magmas of a ring and the module of an algebra
Deliverable: A program that computes in ℤ/m, answers for the operation of the additive or of the multiplicative magma of a ring according to the functor that the request names, and multiplies in an algebra by scalars; and a manifest that says which module an algebra means.
Inspect: `docs/releases/v1.12.md` shows the two answers 5 and 0 for 2 and 3 in ℤ/6 and the product 3 · (1, 4) = (3, 2) in (ℤ/10)²; `cas-peer audit leaves.json | grep '^answer'` prints `answer  cat.associative_algebras  pair.associative_algebras.modules_total  prefer ModuleOverScalars()`.
Acceptance: just test-ci

### Unit 5: T006
Paths: backends/sage_rings.py, leaves.json, tests/conformance/test_ring_magmas.py
Budget: 3h
- [ ] T006 id = "T006"
    order = 4
    prerequisites = ["T005", "dzackgarza/cas-dsl#2:T320", "dzackgarza/cas-dsl#2:T555"]
    requirements = ["FR-001", "FR-002", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute in the integers modulo m and in the two magmas of a ring. Role: leaf. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`. Agent: frontier. Proves: a program computes the operation of the functor that the request names. Full text: [records/v1.12.md](records/v1.12.md), section T006."
    acceptance = "- `just test-file backends/sage_rings.py tests/conformance/test_ring_magmas.py::test_scenarios` prints `1 passed`.\n- `python3 -m pytest -q tests/conformance/test_ring_magmas.py` prints `5 passed`.\n- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 27 claims, 17 registrations, 0 findings`."

### Unit 6: T003
Paths: backends/sage_rings.py, leaves.json, tests/conformance/test_algebra_module.py, tests/conformance/data/no-answer.json, tests/conformance/data/other-answer.json, docs/releases/v1.12.md, README.md
Budget: 2h
- [ ] T003 id = "T003"
    order = 5
    prerequisites = ["T006", "dzackgarza/cas-dsl#2:T555"]
    requirements = ["FR-001", "FR-002", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Multiply an algebra by scalars and answer which module it means. Role: leaf. Items: `075.forget-to-modules`, `026.regular-section`. Agent: frontier. Proves: whoever offers algebras says once which of two modules an algebra means. Full text: [records/v1.12.md](records/v1.12.md), section T003."
    acceptance = "- `just test-file backends/sage_rings.py tests/conformance/test_algebra_module.py::test_scenarios` prints `1 passed`.\n- `python3 -m pytest -q tests/conformance/test_algebra_module.py` prints `4 passed`.\n- `cas-peer audit leaves.json | tail -2` prints\n\n  ```text\n  answer  cat.associative_algebras  pair.associative_algebras.modules_total  prefer ModuleOverScalars()\n  summary: obligations 24  complete 7  partial 17  none 0  cells 68  covered 39  in-progress 0  open 29  undetermined 0  doubly-covered 0\n  ```\n\n- `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws | grep -c '^failed'` prints `0`.\n- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 17 registrations, 0 findings`.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

<!-- itree-task-document:v1:end -->
