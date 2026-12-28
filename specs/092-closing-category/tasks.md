# Tasks for [sets with injective maps, native part](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/16)

The tasks below are the authority for the work of this feature. The first list was rendered from the records in [records/](records/), which hold the full text of each task. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v1.19: Sage computes with injective maps of finite sets
Deliverable: A published revision that answers the four requests of the category of sets with injective maps on finite sets, and the document of the leaf role, checked against the finished tools.
Inspect: `cas-peer audit leaves.json` prints four blocks `087.…` with the finite region covered by `sage-sets` and the infinite region open; `python3 -m pytest -q tests/conformance/test_mono_sets.py` prints only passed tests; one of them counts the 24 injections of a set of 4 elements into itself.
Acceptance: just test-ci

### Unit 1: T002
Paths: docs/roles/leaf.md, AGENTS.md
Budget: 1h
- [ ] T002 id = "T002"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#11:T008", "dzackgarza/lean-cas-dsl-leaves#10:T004"]
    requirements = ["FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the commands of the leaf role document. Role: integration. Agent: weaker. Proves: a new author can work in this repository from one document. Full text: [records/v1.19.md](records/v1.19.md), section T002."
    acceptance = "- `test \"$(wc -l < docs/roles/leaf.md)\" -lt 150` exits 0.\n- The commit message lists every command of the table with its first output line.\n- `just test-commit` exits 0."

### Unit 2: T003
Paths: contract.pin
Budget: 0.5h
- [ ] T003 id = "T003"
    order = 1
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#11:T008", "dzackgarza/lean-cas-dsl-leaves#10:T004", "dzackgarza/lean-cas-dsl-leaf-contracts#19:T001"]
    requirements = ["FR-005"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the interface of sets with injective maps. Role: integration. Agent: weaker. Proves: the new category reaches the leaves as published pages. Full text: [records/v1.19.md](records/v1.19.md), section T003."
    acceptance = "- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M` exits 0. It has a block for each of the four requests `087.…` with both regions `open`, and the state of every older region is unchanged.\n- `just test-commit` exits 0."

### Unit 3: T001
Paths: backends/sage_sets.py, leaves.json, leaves.gap.json, leaves.mixed.json, tests/conformance/test_mono_sets.py, docs/releases/v1.19.md
Budget: 4h
- [ ] T001 id = "T001"
    order = 2
    prerequisites = ["T002", "T003", "dzackgarza/cas-dsl#2:T356"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004", "FR-005", "SC-001", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute injections, fixed-size subsets and partial inverses with Sage. Role: leaf. Items: `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.partial-inverse`. Agent: weaker. Proves: a new category is served by an author who knows the published interface only. Full text: [records/v1.19.md](records/v1.19.md), section T001."
    acceptance = "- `just test-file backends/sage_sets.py tests/conformance/test_mono_sets.py::test_scenarios` prints `1 passed`.\n- `python3 -m pytest -q tests/conformance/test_mono_sets.py` ends with `7 passed`.\n- For M in `leaves.json`, `leaves.gap.json`, `leaves.mixed.json`: `cas-peer audit M | awk '/^[0-9]/{k=$1} k ~ /^087/ && /residual: infinite/' | wc -l` prints `4`, and the last line of `cas-peer audit M` differs from the one after T003 by 4 more `partial`, 4 fewer `none`, 4 more `covered` and 4 fewer `open`.\n- `cas-peer run --manifest leaves.json` on the directories `087.*` below `tests/scenarios/laws` of the contract checkout reports no failure and skips none.\n- `git diff HEAD~1 -- backends/sage_sets.py | grep -c '^-def '` prints `0`.\n- `python3 scripts/check_leaf_rules.py --require-peer` exits 0.\n- `just test-push` exits 0 on the outgoing commits, and `just test-ci` exits 0."

<!-- itree-task-document:v1:end -->
