<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for sets with injective maps, native part (dzackgarza/lean-cas-dsl-leaves#16)

- **Feature:** `092-closing-category`
- **Workflow:** `owner-sdd`

## Milestone v1.19: Sage computes with injective maps of finite sets
- **Deliverable:** A published revision that answers the four requests of the category of sets with injective maps on finite sets, and the document of the leaf role, checked against the finished tools.
- **Inspect:** ``cas-peer audit leaves.json` prints four blocks `087.…` with the finite region covered by `sage-sets` and the infinite region open; `python3 -m pytest -q tests/conformance/test_mono_sets.py` prints only passed tests; one of them counts the 24 injections of a set of 4 elements into itself.`
- **Acceptance:** `just test-ci`
- **Budget:** 6h

### U01 (T002) — 1h [weaker]
Paths: docs/roles/leaf.md, AGENTS.md
- [ ] T002 Run the commands of the leaf role document. Role: integration. Agent: weaker. Proves: a new author can work in this repository from one document. Full text: [records/v1.19.md](records/v1.19.md), section T002. *(after: dzackgarza/lean-cas-dsl-leaves#11:T008, dzackgarza/lean-cas-dsl-leaves#10:T004)*
  - Acceptance: - `test "$(wc -l < docs/roles/leaf.md)" -lt 150` exits 0.
- The commit message lists every command of the table with its first output line.
- `just test-commit` exits 0.

### U02 (T003) — 1h [weaker]
Paths: contract.pin
- [ ] T003 Pin the interface of sets with injective maps. Role: integration. Agent: weaker. Proves: the new category reaches the leaves as published pages. Full text: [records/v1.19.md](records/v1.19.md), section T003. *(after: T002, dzackgarza/lean-cas-dsl-leaf-contracts#19:T001)*
  - Acceptance: - For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0. It has a block for each of the four requests `087.…` with both regions `open`, and the state of every older region is unchanged.
- `just test-commit` exits 0.

### U03 (T001) — 4h [weaker]
Paths: backends/sage_sets.py, leaves.json, leaves.gap.json, leaves.mixed.json, tests/conformance/test_mono_sets.py, docs/releases/v1.19.md
- [ ] T001 Compute injections, fixed-size subsets and partial inverses with Sage. Role: leaf. Items: `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.partial-inverse`. Agent: weaker. Proves: a new category is served by an author who knows the published interface only. Full text: [records/v1.19.md](records/v1.19.md), section T001. *(after: T003, dzackgarza/cas-dsl#2:T356)*
  - Acceptance: - `just test-file backends/sage_sets.py tests/conformance/test_mono_sets.py::test_scenarios` prints `1 passed`.
- `python3 -m pytest -q tests/conformance/test_mono_sets.py` ends with `7 passed`.
- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M | awk '/^[0-9]/{k=$1} k ~ /^087/ && /residual: infinite/' | wc -l` prints `4`, and the last line of `cas-peer audit M` differs from the one after T003 by 4 more `partial`, 4 fewer `none`, 4 more `covered` and 4 fewer `open`.
- `cas-peer run --manifest leaves.json` on the directories `087.*` below `tests/scenarios/laws` of the contract checkout reports no failure and skips none.
- `git diff HEAD~1 -- backends/sage_sets.py | grep -c '^-def '` prints `0`.
- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.
- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0.
