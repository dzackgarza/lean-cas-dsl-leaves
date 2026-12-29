<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for enumeration slice (dzackgarza/lean-cas-dsl-leaves#15)

- **Feature:** `091-enumeration-slice`
- **Workflow:** `owner-sdd`

## Milestone v1.7a: The process for enumerated sets starts and speaks the protocol
- **Deliverable:** A backend process `sage-sets` that negotiates and refuses every request, and a driver that runs the scenarios of the contract against any backend of this repository.
- **Inspect:** `the pinned contract lists the first pairs of integers, (0, 0), (0, −1), (−1, 0), (0, 1), (−1, −1), in the section "Positions in enumerated sets" of its `api/wire-examples.md`, and `backends/sage_sets.py` contains no order yet: `python3 -m pytest -q tests/conformance/test_sets_process.py::test_unsupported` shows that the new process refuses a request instead of guessing an answer`
- **Acceptance:** `just test-ci`
- **Budget:** 3h

### U01 (T013) — 1h [weaker]
Paths: contract.pin
- [ ] T013 Pin the contract of enumerated sets. Role: integration. Agent: weaker. Proves: the present backends conform to the newer contract revision. Full text: [records/v1.7.md](records/v1.7.md), section T013. *(after: dzackgarza/lean-cas-dsl-leaves#11:T003, dzackgarza/lean-cas-dsl-leaf-contracts#17:T002)*
  - Acceptance: - `just conformance` ends with `mismatch 0`.
- `python3 scripts/check_leaf_rules.py` exits 0.
- `python3 -m pytest -q tests/public_contracts` exits 0 in the research image.

### U02 (T001) — 2h [weaker]
Paths: backends/sage_sets.py, leaves.json, tests/conformance/contract.py, tests/conformance/run.py, tests/conformance/scenario.py, tests/conformance/test_sets_process.py
- [ ] T001 Start the backend process and drive it by contract scenarios. Role: leaf. Agent: weaker. Proves: a new backend is connected by a manifest entry and a table of handlers. Full text: [records/v1.7.md](records/v1.7.md), section T001. *(after: T013)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_sets_process.py::test_unsupported` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_sets_process.py` prints `3 passed`.
- `python3 scripts/check_leaf_rules.py` exits 0.

## Milestone v1.7b: Sage enumerates the integers, finite sets and their powers
- **Deliverable:** A backend that returns the element at any position of ℤ, of {0, …, n−1} and of their finite powers, and the position of any element.
- **Inspect:** ``docs/releases/v1.7.md` shows the first eleven pairs of ℤ² as the backend returned them, position 4 with the value (−1, −1), and the position 204 of (7, −3); a reader can compare the list with the order that the contract describes`
- **Acceptance:** `just test-ci`
- **Budget:** 9h

### U03 (T002) — 3h [weaker]
Paths: backends/sage_sets.py, leaves.json, tests/conformance/test_rankings.py
- [ ] T002 Enumerate the standard finite sets and the integers. Role: leaf. Items: `046.nth`, `046.rank`, `046.integers-traversal`, `046.enumeration`. Agent: weaker. Proves: an enumeration is part of the object and is not the iteration order of the engine. Full text: [records/v1.7.md](records/v1.7.md), section T002. *(after: T001, dzackgarza/cas-dsl#2:T305)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_rankings.py::test_basic_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_rankings.py` prints `3 passed`.
- `python3 scripts/check_leaf_rules.py` exits 0.

### U04 (T003) — 4h [frontier]
Paths: backends/sage_sets.py, leaves.json, tests/conformance/test_rankings.py
- [ ] T003 Enumerate the finite powers through the functions of the factor. Role: leaf. Items: `046.product-traversal`, `046.initial-segment`. Agent: frontier. Proves: one algorithm enumerates the powers of every enumerated set. Full text: [records/v1.7.md](records/v1.7.md), section T003. *(after: T002)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_rankings.py::test_power_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_rankings.py` prints `8 passed`.
- `python3 scripts/check_leaf_rules.py` exits 0.

### U05 (T004) — 2h [weaker]
Paths: scripts/check_leaf_rules.py, CONTRIBUTING.md, README.md, docs/releases/v1.7.md, tests/conformance/test_rankings.py
- [ ] T004 Check the owner of enumeration requests and publish the backend. Role: leaf. Items: `046.nth`, `046.rank`, `046.product-traversal`. Agent: weaker. Proves: a second implementation of the traversal cannot enter through another backend. Full text: [records/v1.7.md](records/v1.7.md), section T004. *(after: T003)*
  - Acceptance: - `python3 scripts/check_leaf_rules.py --self-test` prints `leaf rules self-test: 9 cases ok`.
- `python3 scripts/check_leaf_rules.py` exits 0.
- `python3 -m pytest -q tests/conformance/test_rankings.py` prints `10 passed`.
- `python3 -c "import json; print(sum(r['backend'] == 'sage-sets' for r in json.load(open('leaves.json'))['registrations']))"` prints `6`.
- The acceptance recipe of the milestone, `just test-ci`, exits 0.

## Milestone v1.9a: The leaves conform to the contract with coordinates and ring operations
- **Deliverable:** A published revision whose present backends conform to the contract that declares coordinates, ring operations and modules given by an action.
- **Inspect:** ``just conformance` prints the same answers as before for the cardinalities of the finite sets and of ℕ, ℤ and ℚ, now with the newer contract revision; the answers are data that a reader can judge`
- **Acceptance:** `just test-ci`
- **Budget:** 1h

### U06 (T014) — 1h [weaker]
Paths: contract.pin
- [ ] T014 Pin the contract of coordinates, rings and actions. Role: integration. Agent: weaker. Proves: the present backends conform to the newer contract revision. Full text: [records/v1.9.md](records/v1.9.md), section T014. *(after: T004, dzackgarza/lean-cas-dsl-leaf-contracts#17:T014)*
  - Acceptance: - `just conformance` ends with `mismatch 0`.
- `python3 -m pytest -q tests/conformance` exits 0 in the research image.
- `python3 scripts/check_leaf_rules.py` exits 0.

## Milestone v1.9b: Power rings and coordinates in a chosen basis
- **Deliverable:** Sage computes in ℤ, ℚ and their powers, converts between vectors and coordinates in a chosen basis, and multiplies in a module that is given by an action, and no module or ring backend contains a request about positions.
- **Inspect:** ``docs/releases/v1.9.md` shows answers of the backends: for the basis b_i = e_{σ(i)} of ℤ³ with σ = (1, 2, 0) the coordinates (5, 6, 7) give the vector (7, 5, 6), and for two actions of the ring ℤ² on the group ℤ² the products (2, 3) • (5, 7) are (3, 21) and (10, 21). A family of matrices that is no action is refused. A reader can check the values by hand.`
- **Acceptance:** `just test-ci`
- **Budget:** 12h

### U07 (T005) — 3h [weaker]
Paths: backends/sage_rings.py, leaves.json, tests/conformance/test_rings.py
- [ ] T005 Compute in the integers, the rationals and their powers. Role: leaf. Items: `022.function-ring`, `022.limit`. Agent: weaker. Proves: the product ring is computed from its factor. Full text: [records/v1.9.md](records/v1.9.md), section T005. *(after: T014, dzackgarza/cas-dsl#2:T306)*
  - Acceptance: - `just test-file backends/sage_rings.py tests/conformance/test_rings.py::test_power_ring_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_rings.py` exits 0.
- `python3 -c "import json; print(sum(r['backend'] == 'sage-rings' for r in json.load(open('leaves.json'))['registrations']))"` prints `13`.
- `python3 scripts/check_leaf_rules.py` exits 0.

### U08 (T006) — 4h [frontier]
Paths: backends/sage_modules.py, leaves.json, tests/conformance/test_frames.py
- [ ] T006 Convert between vectors and coordinates in a chosen basis. Role: leaf. Items: `054.coordinates`, `056.coordinates`, `054.basis`. Agent: frontier. Proves: a chosen basis gives a coordinate bijection, computed by the free modules of Sage. Full text: [records/v1.9.md](records/v1.9.md), section T006. *(after: T005)*
  - Acceptance: - `just test-file backends/sage_modules.py tests/conformance/test_frames.py::test_permuted_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_frames.py` exits 0.
- `git diff --numstat HEAD~1 -- backends/sage_modules.py` shows added lines, and `git diff HEAD~1 -- backends/sage_modules.py | grep -c '^+def '` prints `4`.
- `python3 scripts/check_leaf_rules.py` exits 0.

### U09 (T007) — 2h [weaker]
Paths: tests/conformance/test_frames.py, tests/conformance/test_owner_rule.py
- [ ] T007 Check the laws of the bases and the separation from enumerations. Role: leaf. Items: `054.coordinates`, `054.basis`. Agent: weaker. Proves: the module backend knows nothing about positions. Full text: [records/v1.9.md](records/v1.9.md), section T007. *(after: T006)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_frames.py tests/conformance/test_owner_rule.py` exits 0.
- `python3 scripts/check_leaf_rules.py` exits 0 on the committed `leaves.json`.

### U10 (T015) — 2h [frontier]
Paths: backends/sage_modules.py, leaves.json, tests/conformance/test_module_action.py
- [ ] T015 Multiply in a module that is given by an action. Role: leaf. Items: `025.from-action`. Agent: frontier. Proves: the group and the action determine the module, and a family that is no action is refused. Full text: [records/v1.9.md](records/v1.9.md), section T015. *(after: T007)*
  - Acceptance: - `just test-file backends/sage_modules.py tests/conformance/test_module_action.py::test_action_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_module_action.py` prints `3 passed`.
- `python3 scripts/check_leaf_rules.py` exits 0.

### U11 (T008) — 1h [weaker]
Paths: docs/releases/v1.9.md
- [ ] T008 Publish the ring and coordinate backends. Role: leaf. Agent: weaker. Proves: the registrations for rings and coordinates are published together. Full text: [records/v1.9.md](records/v1.9.md), section T008. *(after: T015)*
  - Acceptance: - `just test-push` exits 0 on the outgoing commits.
- The acceptance recipe of the milestone, `just test-ci`, exits 0.

## Milestone v1.14: Functions of finite support and the modules of polynomials
- **Deliverable:** Sage enumerates the functions of finite support with values in an infinite or a finite enumerated set, and converts between polynomials over ℤ, ℚ, ℤ/m and their powers and the coefficients in the basis 1, x, x², ….
- **Inspect:** ``docs/releases/v1.14.md` shows the polynomials at the positions 0 to 11 over ℤ and over ℤ/2 in two columns, among them -1 - x and 1 + x² at position 5; `python3 -m pytest -q tests/conformance/test_finite_support.py tests/conformance/test_polynomials.py` prints only passed tests.`
- **Acceptance:** `just test-ci`
- **Budget:** 8h

### U12 (T030) — 1h [weaker]
Paths: contract.pin, leaves.json, tests/conformance/test_algebra_module.py, tests/conformance/data/no-answer.json, tests/conformance/data/other-answer.json, README.md
- [ ] T030 Pin the contract of functions of finite support. Role: integration. Items: `075.forget-to-modules`. Agent: weaker. Proves: an answer that is published for everybody leaves the manifest. Full text: [records/v1.14.md](records/v1.14.md), section T030. *(after: dzackgarza/lean-cas-dsl-leaves#17:T003, dzackgarza/lean-cas-dsl-leaf-contracts#17:T011)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_algebra_module.py` prints `4 passed`.
- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 17 registrations, 0 findings`.

### U13 (T011) — 4h [frontier]
Paths: backends/sage_sets.py, leaves.json, tests/conformance/test_finite_support.py
- [ ] T011 Enumerate the functions of finite support in the sets backend. Role: leaf. Items: `046.finite-support-traversal`, `001.finitely-supported-functions`. Agent: frontier. Proves: a second traversal is a new form of the same operations. Full text: [records/v1.14.md](records/v1.14.md), section T011. *(after: T030, dzackgarza/cas-dsl#2:T340)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_finite_support.py::test_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_finite_support.py` prints `4 passed`.
- `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws | grep -c '^failed'` prints `0`.
- `cas-peer audit leaves.json | tail -1` prints `summary: obligations 24  complete 7  partial 17  none 0  cells 68  covered 39  in-progress 0  open 29  undetermined 0  doubly-covered 0`.
- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 18 registrations, 0 findings`.

### U14 (T012) — 3h [weaker]
Paths: backends/sage_modules.py, leaves.json, tests/conformance/test_polynomials.py, docs/releases/v1.14.md
- [ ] T012 Give polynomials their coefficients in the basis of monomials. Role: leaf. Items: `053.from-basis`, `053.coordinates`, `022.polynomial-ring`. Agent: weaker. Proves: a module without a finite set of generators needs only its coordinate maps. Full text: [records/v1.14.md](records/v1.14.md), section T012. *(after: T011)*
  - Acceptance: - `just test-file backends/sage_modules.py tests/conformance/test_polynomials.py::test_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_polynomials.py` prints `3 passed`.
- `git diff HEAD~1 -- backends/sage_modules.py | grep -c '^+def '` prints `3`, and `git diff HEAD~1 -- backends/sage_modules.py | grep -c '^-def '` prints `0`.
- `python3 scripts/check_leaf_rules.py --require-peer` prints `leaf rules: 4 backends, 28 claims, 20 registrations, 0 findings`.
- `just test-push` exits 0 on the outgoing commits, and the acceptance recipe of the milestone, `just test-ci`, exits 0.

## Milestone v1.17: The enumeration of the rationals
- **Deliverable:** The sets backend gives the rational number at a position and the position of a rational number, and vectors over ℚ are enumerated by the existing traversal of tuples.
- **Inspect:** ``docs/releases/v1.17-rationals.md` shows the first twelve rationals of the published order with their codes, and beside them the first twelve that Sage lists; `git diff --stat <commit of 089 T012> -- backends/sage_modules.py backends/sage_rings.py` prints nothing.`
- **Acceptance:** `just test-ci`
- **Budget:** 5h

### U15 (T031) — 1h [weaker]
Paths: contract.pin
- [ ] T031 Pin the requests for the rationals and the arrows. Role: integration. Items: `046.rationals-traversal`, `001.diagonal`, `041.arrow`. Agent: weaker. Proves: one contract revision serves the two leaf milestones of v1.17. Full text: [records/v1.17.md](records/v1.17.md), section T031. *(after: dzackgarza/lean-cas-dsl-leaves#11:T011, dzackgarza/lean-cas-dsl-leaf-contracts#17:T004)*
  - Acceptance: - `cas-peer audit leaves.json | tail -1` prints the summary of v1.16: the published operations and regions are the same.
- `python3 -m pytest -q tests/conformance -k 'not scenarios'` exits 0.
- `just test-commit` exits 0.

### U16 (T009) — 3h [frontier]
Paths: backends/sage_sets.py, tests/conformance/test_rationals.py
- [ ] T009 Enumerate the rationals in the sets backend. Role: leaf. Items: `046.rationals-traversal`, `046.nth`, `046.rank`, `046.initial-segment`. Agent: frontier. Proves: a new enumerated set is one more form of the same two requests. Full text: [records/v1.17.md](records/v1.17.md), section T009. *(after: T031, dzackgarza/cas-dsl#2:T279)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_rationals.py::test_values` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_rationals.py` exits 0.
- `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws | grep -c '^failed'` prints `0`.
- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.
- `git diff --name-only HEAD~1 -- backends/ 'leaves*.json'` prints only `backends/sage_sets.py`.

### U17 (T010) — 1h [weaker]
Paths: tests/conformance/test_rationals.py, docs/releases/v1.17-rationals.md
- [ ] T010 Check vectors over the rationals and publish. Role: leaf. Items: `054.coordinates`, `054.enumeration`, `046.product-traversal`. Agent: weaker. Proves: a new coefficient ring needs no change in the module backend. Full text: [records/v1.17.md](records/v1.17.md), section T010. *(after: T009)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_rationals.py` exits 0.
- `git diff --exit-code "$(git log --format=%H -1 -- docs/releases/v1.14.md)" HEAD -- backends/sage_modules.py backends/sage_rings.py` prints nothing.
- `cas-peer run --manifest leaves.gap.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws | grep -c '^failed'` prints `0`, and the same with `leaves.mixed.json`.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.
