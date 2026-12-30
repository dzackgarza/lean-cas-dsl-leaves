# Tasks for independent extension and replacement trials [dzackgarza/lean-cas-dsl-leaves#14](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/14)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `090-independent-extension-trials`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v3.118: Sage serves the nine additions, and GAP a second Smith form
Deliverable: A published revision that computes with quandles, Heisenberg groups, double covers, disjoint families and lifts, and in which the Smith form can be taken from Sage or from GAP.
Inspect: `python3 -m pytest -q tests/conformance/test_additions.py -k heisenberg -s` prints `(1,0,0)·(0,1,0) = (1,1,1)` and `(0,1,0)·(1,0,0) = (1,1,0)` modulo 2; `python3 -m pytest -q tests/conformance/test_smith_exchange.py -s` prints the transformations of both programs for one matrix, which differ, and the common diagonal 2, 2, 156.
Acceptance: just test-ci

### Unit U01: T004
Paths: contract.pin
Budget: 0.5h
Agent: weaker
- [ ] T004 id = "T004"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#21:T501", "dzackgarza/lean-cas-dsl-leaves#12:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract revision with the nine additions. Role: integration. Agent: weaker. Proves: the authors of the programs read one published interface. Before backend work in milestone v3.118, the integrator verifies the held suite and records its receipt. Required test commits from dzackgarza/cas-dsl#31: T001 uses T181, T373, T374; T002 uses T374. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T004."
    acceptance = "- `just conformance` ends with `mismatch 0`.\n- `just test-push` exits 0 on the outgoing commit."

### Unit U02: T001
Paths: backends/sage_additions.py, leaves.json, tests/conformance/test_additions.py
Budget: 4h
Agent: frontier
- [ ] T001 id = "T001"
    order = 1
    prerequisites = ["T004"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute the primitive operations of the nine additions with Sage. Role: leaf. Agent: frontier. Proves: new mathematics is served by a new program next to unchanged ones. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T001."
    acceptance = "- `python3 -m pytest -q tests/conformance/test_additions.py` prints `6 passed`.\n- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.\n- `cas-peer audit leaves.json` lists each new obligation with a request as covered on its finite region.\n- `git diff --name-only HEAD~1 -- backends` prints only `backends/sage_additions.py`."

### Unit U03: T002
Paths: backends/gap_smith.py, tests/fixtures/leaves-smith-gap.json, tests/conformance/test_smith_exchange.py
Budget: 3h
Agent: frontier
- [ ] T002 id = "T002"
    order = 2
    prerequisites = ["T004"]
    requirements = ["FR-004", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute the Smith form with transformations in GAP. Role: leaf. Items: `matrices-r.smith-form`. Agent: frontier. Proves: an operation can be computed by another system without a change for its users. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T002."
    acceptance = "- `python3 -m pytest -q tests/conformance/test_smith_exchange.py` prints `3 passed`.\n- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.\n- `git diff --name-only HEAD~1` lists the three paths of this task."

### Unit U04: T003
Paths: leaves.json, tests/fixtures/**, tests/conformance/test_exchange_manifests.py, README.md
Budget: 2h
Agent: weaker
- [ ] T003 id = "T003"
    order = 3
    prerequisites = ["T001", "T002"]
    requirements = ["FR-003", "FR-005"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Publish the additions and the four manifests of the exchange. Role: integration. Agent: weaker. Proves: which program answers is decided by the manifest and by nothing else. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T003."
    acceptance = "- `python3 -m pytest -q tests/conformance/test_exchange_manifests.py` prints `5 passed`, one test per manifest.\n- `just conformance` ends with `mismatch 0`.\n- `just test-ci` exits with status 0."

<!-- itree-task-document:v1:end -->
