# Tasks for native development feedback [dzackgarza/lean-cas-dsl-leaves#12](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/12)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `000-feedback-loop`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v1.1: Contributors can verify the backend change they are about to share
Deliverable: A contributor can test a registered backend through its real process, detect a wrong answer in under a minute and verify that checks run on exactly the staged or outgoing content.
Inspect: Run just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection on the released cardinality backend. Change the answer for a three-element set to four and check that the failure names both values. Stage a broken binding, repair only the working tree and confirm the commit check still refuses the staged content. Compare the revisions checked on push with the outgoing commits.
Acceptance: just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input

### Unit U01: T001
Paths: justfile, backends/engine_python.py, tests/leaf_process.py, tests/conftest.py, tests/focus.tsv, tests/test_feedback_invocation.py, tests/conformance/run.py, CONTRIBUTING.md, specs/000-feedback-loop/**
Budget: 3h
Token budget: 14571
Agent: frontier
- [x] T001 id = "T001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#11:T009"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-005", "SC-001"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Run one test case against the process that the manifest names. Role: leaf. Agent: frontier. Proves: a change of a backend is seen in the reply of the real process within a minute. Full text: [records/v1.3.md](records/v1.3.md), section T001. Budget: 3h. Token budget: 14571."
    acceptance = "```console\n$ just setup && just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection\n...\n1 passed in ...\n$ just test-file backends/no_such_file.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection; echo $?\n...\n2\n$ python3 -m pytest -q tests/test_feedback_invocation.py; echo $?\n7 passed in ...\n0\n```\n\n`just conformance` prints the same lines as before the commit, and `just test-commit` exits 0."

### Unit U08: T612
Paths: tests/leaf_process.py, tests/test_feedback_invocation.py, specs/000-feedback-loop/plan.json, specs/000-feedback-loop/tasks.md
Budget: 0.5h
Token budget: 4522
Agent: frontier
- [x] T612 id = "T612"
    order = 1
    prerequisites = ["T001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-005", "SC-001"]
    evidence = {"pending": "The peer must observe the exact version 3 handshake and request. The missing module still reports EngineUnavailable with status 69. Keep all original T001 observations and acceptance."}
    goals = []
    description = "Correct T001 after decision 797 F1 and F2. Select the request format by the advertised contract and echo the protocol and contract in hello. Check a protocol 3 request over pipes alongside the released backend. Make the missing engine test survive an interpreter restart and retain exit 69. Role: leaf. Agent: frontier. Budget: 0.5h. Token budget: 4522. The [measured Python module and subprocess fixture](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11#issuecomment-8124593283) on gpt-6.3-astra, receipt 9fccfe8e736e, bounds this pair of corrections with a new framed peer."
    acceptance = "```console\n$ just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_failures_are_distinguished\n...\n1 passed in ...\n$ just setup && just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection\n...\n1 passed in ...\n$ just test-file backends/no_such_file.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection; echo $?\n...\n2\n$ python3 -m pytest -q tests/test_feedback_invocation.py; echo $?\n7 passed in ...\n0\n```\n\n`just conformance` prints the same lines as before the commit, and `just test-commit` exits 0."

### Unit U02: T002
Paths: justfile, scripts/check_committed.sh, tests/test_feedback_hooks.py, CONTRIBUTING.md, specs/000-feedback-loop/**
Budget: 2h
Token budget: 14571
Agent: frontier
- [ ] T002 id = "T002"
    order = 2
    prerequisites = ["T001"]
    requirements = ["FR-004", "FR-005", "SC-002"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Check the staged content and the outgoing commits. Role: leaf. Agent: frontier. Proves: the content that is tested is the content that is committed or pushed. Full text: [records/v1.3.md](records/v1.3.md), section T002. This assignment covers only T002 under [#12](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/12). T001 and its correction T612 were completed under [#10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10#issuecomment-8223279854). Budget: 2h. Token budget: 14571."
    acceptance = "```console\n$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_staged_broken_binding_is_selected\n...\n1 passed in ...\n$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input\n...\n1 passed in ...\n$ git add -A && just test-commit; echo $?\n...\n0\n```"

## Milestone v2.17: Maintained transport and traceable backend runs
Deliverable: Backends answer through the maintained message transport, and a contributor can trace each request, process and result to the published revision that ran it and verify which independent examples preceded implementation.
Inspect: Run just conformance and compare answers with the prior release. Run just timing-history test-file and inspect one run with its revision, result, duration and child backend requests.
Acceptance: just test-ci

### Unit U06: T610
Paths: contract.pin, tests/conformance/**, tests/leaf_process.py, tests/test_transport.py, README.md, CONTRIBUTING.md
Budget: 3h
Agent: weaker
- [ ] T610 id = "T610"
    order = 3
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T612"]
    requirements = ["FR-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Move the backends and their test clients to cas-computation/4. Role: integration. Agent: weaker. Proves: the actual leaves use the published transport. Full text: [the original record](../094-version-2/records/V2-M00.md), section T610. This is the original issue #18 T610 obligation, moved here without changing its acceptance."
    acceptance = "- `just conformance` prints the same lines as at the previous commit and exits 0.\n- `git diff --name-only HEAD~1 -- backends | wc -l` prints `0`.\n- `cas-peer audit leaves.json` exits 0.\n- `just test-commit` exits 0."

### Unit U04: T003
Paths: justfile, tests/conftest.py, tests/leaf_process.py, tests/test_feedback_history.py, .github/workflows/ci.yml, CONTRIBUTING.md, records/timing/**
Budget: 4h
Agent: frontier
- [ ] T003 id = "T003"
    order = 4
    prerequisites = ["T001", "T002", "dzackgarza/lean-cas-dsl-leaves#11:T042", "dzackgarza/lean-cas-dsl-leaves#11:T008", "dzackgarza/ai#84:T004", "dzackgarza/ai-review-ci#573:T009", "dzackgarza/ai-review-ci#573:T010"]
    requirements = ["FR-005", "FR-006", "FR-007"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Record each run and each request to a backend. Role: integration. Items: `001.map`, `001.compose`, `001.evaluate`. Agent: frontier. Proves: the time of one request to an engine is read from the published history. Full text: [records/later.md](records/later.md), section T003."
    acceptance = "- `just test-file backends/sage_backend.py tests/test_feedback_history.py::test_current_native_call_history` prints `1 passed`.\n- `just timing-history test-file` lists this run after the next commit through the workflow.\n- `just conformance` prints the same lines as before the commit.\n- `just test-commit` exits 0."

### Unit U05: T600
Paths: tests/test_feedback_history.py, records/timing/**
Budget: 3h
Agent: weaker
- [ ] T600 id = "T600"
    order = 5
    prerequisites = ["T003"]
    requirements = ["FR-006", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare the published history of two revisions. Role: test. Agent: weaker. Proves: failed, interrupted and successful runs are published once and with their cause. Full text: [records/later.md](records/later.md), section T600."
    acceptance = "- `python3 -m pytest -q tests/test_feedback_history.py::test_current_history_tuple_identity` prints `1 passed` in a clone in which no test was run.\n- `just timing-history test-push` lists one run for each of the two commits.\n- `just test-ci` exits 0."

### Unit U07: T611
Paths: scripts/check_sealed_inputs.py, tests/test_sealed_inputs.py, justfile, CONTRIBUTING.md
Budget: 4h
Agent: frontier
- [ ] T611 id = "T611"
    order = 6
    prerequisites = ["T610", "T600"]
    requirements = ["FR-009"]
    evidence = {"pending": "Focused cases and the receipt for a held integration revision."}
    goals = []
    description = "Bind each backend change to independently sealed examples. Role: integration. Agent: frontier. Proves: a contributor cannot start backend work against an unsealed or substituted suite. Full text: [records/later.md](records/later.md), section T611."
    acceptance = "Run `just test-file tests/test_sealed_inputs.py`. A valid held suite admits the pin and records the exact target without a push. Missing, extra or duplicated rows, a wrong issue, a task from a sibling branch, a moved tag, an unchecked task, changed seal contents and a missing receipt each refuse admission. The backend workspace receives no test files or expected values."

<!-- itree-task-document:v1:end -->
