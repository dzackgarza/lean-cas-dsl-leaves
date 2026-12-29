<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for independent extension and replacement trials (dzackgarza/lean-cas-dsl-leaves#14)

- **Feature:** `090-independent-extension-trials`
- **Workflow:** `owner-sdd`

## Milestone v3.116: Sage serves the nine additions, and GAP a second Smith form
- **Deliverable:** A published revision that computes with quandles, Heisenberg groups, double covers, disjoint families and lifts, and in which the Smith form can be taken from Sage or from GAP.
- **Inspect:** ``python3 -m pytest -q tests/conformance/test_additions.py -k heisenberg -s` prints `(1,0,0)·(0,1,0) = (1,1,1)` and `(0,1,0)·(1,0,0) = (1,1,0)` modulo 2; `python3 -m pytest -q tests/conformance/test_smith_exchange.py -s` prints the transformations of both programs for one matrix, which differ, and the common diagonal 2, 2, 156.`
- **Acceptance:** `just test-ci`
- **Budget:** 10h

### U01 (T004) — 1h [weaker]
Paths: contract.pin
- [ ] T004 Pin the contract revision with the nine additions. Role: integration. Agent: weaker. Proves: the authors of the programs read one published interface. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T004. *(after: dzackgarza/lean-cas-dsl-leaf-contracts#21:T501, dzackgarza/cas-dsl#31:T374)*
  - Acceptance: - `just conformance` ends with `mismatch 0`.
- `just test-push` exits 0 on the outgoing commit.

### U02 (T001) — 4h [frontier]
Paths: backends/sage_additions.py, leaves.json, tests/conformance/test_additions.py
- [ ] T001 Compute the primitive operations of the nine additions with Sage. Role: leaf. Agent: frontier. Proves: new mathematics is served by a new program next to unchanged ones. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T001. *(after: T004)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_additions.py` prints `6 passed`.
- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.
- `cas-peer audit leaves.json` lists each new obligation with a request as covered on its finite region.
- `git diff --name-only HEAD~1 -- backends` prints only `backends/sage_additions.py`.

### U03 (T002) — 3h [frontier]
Paths: backends/gap_smith.py, tests/fixtures/leaves-smith-gap.json, tests/conformance/test_smith_exchange.py
- [ ] T002 Compute the Smith form with transformations in GAP. Role: leaf. Items: `matrices-r.smith-form`. Agent: frontier. Proves: an operation can be computed by another system without a change for its users. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T002. *(after: T004)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_smith_exchange.py` prints `3 passed`.
- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.
- `git diff --name-only HEAD~1` lists the three paths of this task.

### U04 (T003) — 2h [weaker]
Paths: leaves.json, tests/fixtures/**, tests/conformance/test_exchange_manifests.py, README.md
- [ ] T003 Publish the additions and the four manifests of the exchange. Role: integration. Agent: weaker. Proves: which program answers is decided by the manifest and by nothing else. Full text: [records/V3-BASE.md](records/V3-BASE.md), section T003. *(after: T001, T002)*
  - Acceptance: - `python3 -m pytest -q tests/conformance/test_exchange_manifests.py` prints `5 passed`, one test per manifest.
- `just conformance` ends with `mismatch 0`.
- `just test-ci` exits with status 0.
