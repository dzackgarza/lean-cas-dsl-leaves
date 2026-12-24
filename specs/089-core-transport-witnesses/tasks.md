# Tasks for [core transport witnesses](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)

The tasks below are the authority for the work of this feature. The first list was rendered from the records in [records/](records/), which hold the full text of each task. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v1.1: The five rules for a leaf are checked at each commit
Deliverable: A check that refuses a backend which breaks one of the five rules, run by the commit recipe.
Inspect: `CONTRIBUTING.md` gives the five rules with the reason for each; a reader can judge whether they separate the backends. After `sed -i '1i import sage_modules' backends/sage_symbolic.py` the command `python3 scripts/check_leaf_rules.py` prints `rule 1: backends/sage_symbolic.py uses backends/sage_modules.py`
Acceptance: just test-ci

### Unit 1: T010
Paths: scripts/check_leaf_rules.py, contract.pin, .gitignore, justfile, CONTRIBUTING.md, specs/089-core-transport-witnesses/tasks.md
Budget: 3h
- [ ] T010 id = "T010"
    order = 0
    prerequisites = []
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the five leaf rules at each commit. Role: leaf. Agent: frontier. Proves: a leaf reaches other leaves only through the published interface. Full text: [records/v1.1.md](records/v1.1.md), section T010."
    acceptance = "```console\n$ python3 scripts/check_leaf_rules.py --self-test && python3 scripts/check_leaf_rules.py; echo $?\nleaf rules self-test: 8 cases ok\nleaf rules: 11 backends, 115 registrations, 0 findings\n0\n$ sed -i '1i import sage_modules' backends/sage_symbolic.py && just test-commit; echo $?\nrule 1: backends/sage_symbolic.py uses backends/sage_modules.py\n...\n1\n$ git checkout backends/sage_symbolic.py && just test-ci; echo $?\n...\n0\n```"

## Milestone v1.2: The Sage leaf answers cardinality through the contract
Deliverable: A manifest that the pinned contract admits, and a Sage backend that answers the complete cardinality request for the six countable named sets, and a compiled package of the backends that other repositories run without their source.
Inspect: `just conformance` prints one line for each request. Among them are `ok obj.sets.fin(3) = finite(3)`, `ok obj.sets.integers() = aleph0()` and `ok obj.sets.rationals() = aleph0()`: ℤ and ℚ have the same cardinality ℵ₀. The request for the real numbers is answered with an error and not with ℵ₀.
Acceptance: just conformance

### Unit 2: T009
Paths: leaves.json, backends/sage_backend.py, tests/conformance/**, scripts/package.py, justfile
Budget: 3h
- [ ] T009 id = "T009"
    order = 1
    prerequisites = ["T010"]
    requirements = ["FR-006", "SC-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Admit the cardinality leaf and check it by requests on the wire. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: a leaf is usable from its published interface alone. Full text: [records/v1.2.md](records/v1.2.md), section T009."
    acceptance = "```console\n$ just conformance\nok obj.sets.fin(0) = finite(0)\nok obj.sets.fin(1) = finite(1)\nok obj.sets.fin(3) = finite(3)\nok obj.sets.fin(1000003) = finite(1000003)\nok obj.sets.naturals() = aleph0()\nok obj.sets.positive_naturals() = aleph0()\nok obj.sets.primes() = aleph0()\nok obj.sets.integers() = aleph0()\nok obj.sets.rationals() = aleph0()\nok meth.cardinality obj.sets.reals() error\nok meth.cardinality obj.sets.fin(-1) error\nok meth.cardinality obj.sets.fin(3) error\nok meth.unknown obj.sets.fin(3) unsupported\nconformance 13 cases  ok 13  mismatch 0\n$ /sage/.venv/bin/python3 scripts/package.py /tmp/package\npackage 1 manifests, 2 compiled files\n$ find /tmp/package -name '*.py' | wc -l\n0\n$ python3 tests/conformance/run.py --root /tmp/package | tail -1\nconformance 13 cases  ok 13  mismatch 0\n$ python3 scripts/check_leaf_rules.py\nleaf rules: 1 backends, 6 registrations, 0 findings\n$ just test-commit; echo $?\n...\n0\n```\n\nThe third to fifth command are run in the research image."

## Milestone v1.4a: Finite sets and maps in Sage
Deliverable: A published revision whose Sage backend answers the requests for finite sets, maps, isomorphisms and squares of maps, and accepts its own returned maps as arguments.
Inspect: `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_map_composition` prints the two maps of the test and the values 1, 0, 1 of their composite, which Sage computed; a reader can compose the two maps by hand and compare
Acceptance: just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps

### Unit 3: T013
Paths: contract.pin, backends/sage_backend.py, tests/leaf_process.py, tests/conformance/cardinality.json, tests/conformance/run.py
Budget: 2h
- [ ] T013 id = "T013"
    order = 2
    prerequisites = ["T009", "dzackgarza/lean-cas-dsl-leaves#10:T002", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T010", "dzackgarza/cas-dsl#2:T303"]
    requirements = ["FR-001", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Speak the published protocol with the cardinality backend. Role: leaf. Items: `002.cardinality`. Agent: frontier. Proves: the same thirteen answers are given after a change of the protocol. Full text: [records/v1.4.md](records/v1.4.md), section T013."
    acceptance = "- `just conformance` prints the lines of milestone v1.2 with the same values, except the line of the replaced case, and ends with `conformance 13 cases  ok 13  mismatch 0`.\n- `grep -c 'method_invocation' backends/sage_backend.py` prints `0`.\n- `cas-peer run` of the contract checkout, with `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `\"status\":\"ok\"`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 6 registrations, 0 findings`."

### Unit 4: T001
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py, tests/focus.tsv
Budget: 3h
- [ ] T001 id = "T001"
    order = 3
    prerequisites = ["T013"]
    requirements = ["FR-001", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Compute with finite sets and arbitrary maps between them. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `002.iso`, `002.cardinality`, `005.cardinality`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`. Agent: frontier. Proves: a map that the backend returned can be composed, evaluated and compared like any other. Full text: [records/v1.4.md](records/v1.4.md), section T001."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_map_composition` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.\n- `just conformance` ends with `conformance 13 cases  ok 13  mismatch 0`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 22 registrations, 0 findings`.\n- `cas-peer run` of the contract checkout, with the scenario `tests/scenarios/core/cardinality.json` and the command of the manifest, prints `\"status\":\"ok\"`."

## Milestone v1.4b: Sums and products in Sage
Deliverable: A published revision whose Sage backend computes disjoint unions and products of finite sets with their maps and their universal maps.
Inspect: `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_copair_returned_map` prints `1 passed`; the report shows the values 1, 0, 1 of the copairing
Acceptance: just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations

### Unit 5: T002
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py
Budget: 3h
- [ ] T002 id = "T002"
    order = 4
    prerequisites = ["T001"]
    requirements = ["FR-001", "FR-003", "FR-004", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Compute sums and products with their universal maps. Role: leaf. Items: `001.terminal`, `001.product`, `001.coproduct`, `001.compose`, `001.equal-maps`, `002.cardinality`, `062.coslice-forget`. Agent: frontier. Proves: injections, projections and universal maps are values that later requests use. Full text: [records/v1.4.md](records/v1.4.md), section T002."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_copair_returned_map` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_finite_public_objects_maps` prints `1 passed`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 37 registrations, 0 findings`.\n- `cas-peer run` of the contract checkout, with each of the four files in `tests/scenarios/core/` and the command of the manifest, prints `\"status\":\"ok\"`.\n- `just test-push` exits 0."

## Milestone v1.5: Pointed sets in Sage
Deliverable: A published revision whose Sage backend builds sets with a chosen point and the maps between them that preserve it, and returns the point, the set and the underlying map.
Inspect: `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map` shows that the swap of {0, 1} is accepted as a map from (M, 0) to (M, 1) with the values 1, 0, and that the identity is refused for the same two pointed sets, because it does not send the point 0 to the point 1
Acceptance: just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps

### Unit 6: T003
Paths: backends/sage_backend.py, leaves.json, tests/public_contracts/test_core_transport.py
Budget: 3h
- [ ] T003 id = "T003"
    order = 5
    prerequisites = ["T002", "dzackgarza/cas-dsl#2:T304"]
    requirements = ["FR-001", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Build pointed sets and check that maps preserve the point. Role: leaf. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: the chosen point is part of the object, and a map that moves it is refused. Full text: [records/v1.5.md](records/v1.5.md), section T003."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps` prints `1 passed`.\n- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_selected_sum_product_continuations` prints `1 passed`.\n- `python3 scripts/check_leaf_rules.py` prints `leaf rules: 1 backends, 42 registrations, 0 findings`.\n- `just test-push` exits 0."

## Milestone v1.15: Values that a backend keeps follow the lifetime rules
Deliverable: A published revision whose backends pass the scenarios on returned maps, on loss and release, and on the transfer of a finite set or map to another process.
Inspect: `docs/releases/v1.15.md` shows for X = Fin 2 and Y = Fin 3 a map out of the sum X + Y that was returned by one request and is composed with the two injections in later ones, with the values of both composites; `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k lifetime` prints `5 passed`.
Acceptance: just test-ci

### Unit 7: T012
Paths: contract.pin, scripts/check_leaf_rules.py, tests/public_contracts/test_core_transport.py, docs/releases/v1.15.md, README.md
Budget: 2h
- [ ] T012 id = "T012"
    order = 6
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#15:T012", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T003", "dzackgarza/cas-dsl#2:T340"]
    requirements = ["FR-003", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Adopt the lifetime and transfer rules in all backends. Role: integration. Items: `001.map`, `001.evaluate`, `001.product`, `001.coproduct`. Agent: weaker. Proves: a returned map is used in later requests and is never answered after it was lost. Full text: [records/v1.15.md](records/v1.15.md), section T012."
    acceptance = "- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k lifetime` exits 0 with 5 passed tests.\n- `git diff --exit-code HEAD~1 -- backends/ leaves.json` prints nothing after the commit.\n- `python3 scripts/check_leaf_rules.py --self-test` prints `leaf rules self-test: 14 cases ok`, and `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 20 registrations, 0 findings`.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.16: A second engine for finite sets and pointed sets
Deliverable: A backend that computes finite sets, maps, sums, products and pointed sets in GAP, and two further manifests: one that uses it for all of them, and one that divides the operations between Sage and GAP.
Inspect: `docs/engines/gap-finsets.md` shows the product of {0, 1} and {0, 1, 2} as the engine lists it and as the backend publishes it, with (1, 0) at position 3 in the second list; `cas-peer audit leaves.gap.json` ends with the same summary as `cas-peer audit leaves.json`.
Acceptance: just test-ci

### Unit 8: T004
Paths: backends/gap_backend.py, leaves.gap.json, tests/public_contracts/test_core_transport.py, docs/engines/gap-finsets.md
Budget: 4h
- [ ] T004 id = "T004"
    order = 7
    prerequisites = ["T012", "dzackgarza/cas-dsl#2:T221"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Bind the finite sets and maps of the GAP package FinSetsForCAP. Role: leaf. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `001.product`, `001.coproduct`, `002.cardinality`, `062.pointed-set`, `062.point`, `062.forget`. Agent: frontier. Proves: a second representation of finite sets satisfies the same equations at the same public interface. Full text: [records/v1.16.md](records/v1.16.md), section T004."
    acceptance = "- `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_cap_nonidentity_map_comparison` prints `1 passed`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k cap` exits 0 with 4 passed tests.\n- `python3 scripts/check_leaf_rules.py` exits 0; rule 1 finds no use of another backend.\n- `git diff --name-only HEAD~1 -- backends/` prints only `backends/gap_backend.py`."

### Unit 9: T011
Paths: leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.16.md, README.md
Budget: 2h
- [ ] T011 id = "T011"
    order = 8
    prerequisites = ["T004"]
    requirements = ["FR-004", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the manifests for one engine and for two engines. Role: leaf. Items: `001.map`, `001.product`, `001.coproduct`, `062.pointed-set`. Agent: weaker. Proves: the choice of an engine is data in a manifest and appears in no program. Full text: [records/v1.16.md](records/v1.16.md), section T011."
    acceptance = "- `cas-peer audit leaves.gap.json | tail -1` and `cas-peer audit leaves.mixed.json | tail -1` print `summary: obligations 24  complete 7  partial 17  none 0  cells 68  covered 39  in-progress 0  open 29  undetermined 0  doubly-covered 0`, as for `leaves.json`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py::test_manifests_cover_the_same` exits 0.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0. It reads the three manifests.\n- `git diff --exit-code HEAD~1 -- backends/ leaves.json` prints nothing after the commit.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.17: New constructions on unchanged backends
Deliverable: A published revision in which the diagonal of a pointed set and the category of arrows of pointed sets are computed by both engines without a new claim, handler or line of a backend.
Inspect: `docs/releases/v1.17.md` shows the square (u, v) from h to k with its four maps, the two equal composites 0 ↦ 0, 1 ↦ 1, and its image under the diagonal functor at 1, computed by Sage and by GAP; `git diff --stat <commit of 091 T010> -- backends/ 'leaves*.json'` prints nothing.
Acceptance: just test-ci

### Unit 10: T005
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.17.md
Budget: 2h
- [ ] T005 id = "T005"
    order = 9
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#15:T010", "dzackgarza/cas-dsl#2:T223"]
    requirements = ["FR-005", "FR-006", "SC-002"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Check that the existing backends serve the diagonal and the arrow category. Role: leaf. Items: `001.diagonal`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `041.identity-functor`. Agent: frontier. Proves: a derived construction reaches a backend as requests that it already serves. Full text: [records/v1.17.md](records/v1.17.md), section T005."
    acceptance = "- `just test-file backends/gap_backend.py tests/public_contracts/test_core_transport.py::test_arrow_diagonal_nonidentity_square` exits 0.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k \"arrow or frozen\"` exits 0 with 4 passed tests: the two tests for each of the two manifests.\n- `git diff --exit-code HEAD~1 -- backends/ 'leaves*.json' contract.pin` prints nothing after the commit.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.18a: The published backends of the core
Deliverable: One published revision in which every claim of the three manifests passes its scenarios and the tests of this repository.
Inspect: open `docs/releases/v1.18.md`; it lists each claim with its region, its engine and the scenarios that reach it.
Acceptance: just test-ci

### Unit 11: T030
Paths: contract.pin
Budget: 0.5h
- [ ] T030 id = "T030"
    order = 10
    prerequisites = ["T005", "dzackgarza/lean-cas-dsl-leaves#15:T010", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T006"]
    requirements = ["FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the published contract of the core. Role: integration. Agent: weaker. Proves: the backends and the frozen kernel use one contract revision. Full text: [records/v1.18.md](records/v1.18.md), section T030."
    acceptance = "- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0 with the summary of v1.17.\n- `just test-commit` exits 0."

### Unit 12: T006
Paths: docs/releases/v1.18.md, README.md
Budget: 2h
- [ ] T006 id = "T006"
    order = 11
    prerequisites = ["T030"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-006", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Publish the backends of the core with their claims. Role: leaf. Agent: frontier. Proves: what the backends claim is stated exactly and has run on one revision. Full text: [records/v1.18.md](records/v1.18.md), section T006."
    acceptance = "- `python3 -m pytest -q tests` exits 0.\n- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0, and `cas-peer run --manifest M` on the directories `core`, `laws`, `rankings` and `frames` below `tests/scenarios` of the contract checkout prints no line that begins with `failed`.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.\n- `git diff --name-only HEAD~1` lists no file below `backends/` and no manifest."

## Milestone v1.18b: The operations of the independent trial
Deliverable: A published revision that serves the new requests of the construction C17 by added functions, while every older function and claim is unchanged.
Inspect: `git diff <commit of T006> -- backends/ 'leaves*.json'` shows added lines only; `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k post_b` prints only passed tests.
Acceptance: just test-ci

### Unit 13: T031
Paths: contract.pin
Budget: 0.5h
- [ ] T031 id = "T031"
    order = 12
    prerequisites = ["T006", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T009"]
    requirements = ["FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract with the two independent constructions. Role: integration. Agent: weaker. Proves: the new operations reach the leaves as published pages and in no other way. Full text: [records/v1.18.md](records/v1.18.md), section T031."
    acceptance = "- `cas-peer audit leaves.json` exits 0. Each primitive of C17 has a block whose regions are all `open`, and the state of every older region is that of T006.\n- `just test-commit` exits 0."

### Unit 14: T007
Paths: backends/sage_backend.py, leaves.json, leaves.gap.json, leaves.mixed.json, tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
Budget: 4h
- [ ] T007 id = "T007"
    order = 13
    prerequisites = ["T031", "dzackgarza/cas-dsl#2:T183"]
    requirements = ["FR-005", "FR-006", "FR-007", "SC-003"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Serve the new requests of the construction C17. Role: leaf. Agent: weaker. Proves: an operation that was unknown when the backends were written is added without a change of an older one. Full text: [records/v1.18.md](records/v1.18.md), section T007."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_post_b_new_source_primitives` prints `1 passed`.\n- `python3 -m pytest -q tests/public_contracts/test_core_transport.py -k post_b` ends with `3 passed` and a number of deselected tests.\n- `git diff <commit of T006> -- backends/ 'leaves*.json' | grep -c '^-[^-]'` prints `0`, or the number of lines whose only change is an added comma in a manifest.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0, and `cas-peer audit M` exits 0 for the three manifests.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

## Milestone v1.18c: The verified final state of the core backends
Deliverable: A record that the final revision differs from the one before the trial by additions only and passes every check from a fresh clone.
Inspect: open `docs/releases/v1.18.md`, section "Verification".
Acceptance: just test-ci

### Unit 15: T008
Paths: tests/public_contracts/test_core_transport.py, docs/releases/v1.18.md
Budget: 1h
- [ ] T008 id = "T008"
    order = 14
    prerequisites = ["T007", "dzackgarza/cas-dsl#2:T184"]
    requirements = ["FR-008", "SC-004"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Verify the final revision against the one before the trial. Role: leaf. Agent: weaker. Proves: the independent trial changed nothing that existed. Full text: [records/v1.18.md](records/v1.18.md), section T008."
    acceptance = "- `just test-file backends/sage_backend.py tests/public_contracts/test_core_transport.py::test_final_tuple_base_and_additions` prints `1 passed`.\n- `git diff --name-only HEAD~1` lists the two paths of this task.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

<!-- itree-task-document:v1:end -->
