# Tasks for [native development feedback](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10)

The tasks below are the authority for the work of this feature. The first list was rendered from the records in [records/](records/), which hold the full text of each task. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v1.3: One backend, one test, one command
Deliverable: A command that runs one test case against one real backend process, and commit and push checks that run these cases on exactly the committed content.
Inspect: `just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection` prints `1 passed`; after `finite_cardinal(int(c))` is replaced by `finite_cardinal(int(c) + 1)` in `backends/sage_backend.py` the same command fails and shows that the set {0, 1, 2} was expected to have 3 elements and was given 4.
Acceptance: just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input

### Unit 1: T001
Paths: justfile, backends/engine_python.py, tests/leaf_process.py, tests/conftest.py, tests/focus.tsv, tests/test_feedback_invocation.py, tests/conformance/run.py, CONTRIBUTING.md, specs/000-feedback-loop/**
Budget: 3h
- [ ] T001 id = "T001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#11:T009"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-005", "SC-001"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Run one test case against the process that the manifest names. Role: leaf. Agent: frontier. Proves: a change of a backend is seen in the reply of the real process within a minute. Full text: [records/v1.3.md](records/v1.3.md), section T001."
    acceptance = "```console\n$ just setup && just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection\n...\n1 passed in ...\n$ just test-file backends/no_such_file.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection; echo $?\n...\n2\n$ python3 -m pytest -q tests/test_feedback_invocation.py; echo $?\n7 passed in ...\n0\n```\n\n`just conformance` prints the same lines as before the commit, and `just test-commit` exits 0."

### Unit 2: T002
Paths: justfile, scripts/check_committed.sh, tests/test_feedback_hooks.py, CONTRIBUTING.md, specs/000-feedback-loop/**
Budget: 2h
- [ ] T002 id = "T002"
    order = 1
    prerequisites = ["T001"]
    requirements = ["FR-004", "FR-005", "SC-002"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Check the staged content and the outgoing commits. Role: leaf. Agent: frontier. Proves: the content that is tested is the content that is committed or pushed. Full text: [records/v1.3.md](records/v1.3.md), section T002."
    acceptance = "```console\n$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_staged_broken_binding_is_selected\n...\n1 passed in ...\n$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input\n...\n1 passed in ...\n$ git add -A && just test-commit; echo $?\n...\n0\n```"

## Milestone v1.18: The complete check of the backends in CI
Deliverable: A CI run that starts the real engines, sends requests through the contract, and states what it did and did not establish.
Inspect: `gh run view --log` of the last run on `main` ends with the table of the recipe `test-ci`, with one row for each of the steps syntax, manifest, rules, requests, scenarios and tests, and with the sentence that says what this run does not decide.
Acceptance: just test-ci

### Unit 3: T004
Paths: justfile, .github/workflows/ci.yml, scripts/ci_summary.py, tests/ci/**, README.md
Budget: 2h
- [ ] T004 id = "T004"
    order = 2
    prerequisites = ["T001", "T002", "dzackgarza/lean-cas-dsl-leaves#11:T008"]
    requirements = ["FR-001", "FR-002", "FR-004", "FR-006", "SC-001", "SC-002"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Run the real engines in CI with the same commands as at the desk. Role: integration. Agent: weaker. Proves: a wrong backend cannot pass CI, and CI does not claim more than it checked. Full text: [records/v1.18.md](records/v1.18.md), section T004."
    acceptance = "- `python3 -m pytest -q tests/ci` ends with `4 passed`.\n- `just test-ci` exits 0, and its table has six rows with 0 failures and a positive number of cases in each.\n- After the push, `gh run list --commit \"$(git rev-parse HEAD)\" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`."

## Milestone v2.17: Timing records of every run of this repository
Deliverable: Every setup, test, hook and CI run of this repository leaves one record in the shared format, with one child for each backend process that it started, and the published records are compared from a fresh clone.
Inspect: `just timing-history test-file` prints one line for each recorded run of `just test-file` with its revision, result and duration.
Acceptance: just test-ci

### Unit 4: T003
Paths: justfile, tests/conftest.py, tests/leaf_process.py, tests/test_feedback_history.py, .github/workflows/ci.yml, CONTRIBUTING.md, records/timing/**
Budget: 4h
- [ ] T003 id = "T003"
    order = 3
    prerequisites = ["T001", "T002", "T004", "dzackgarza/lean-cas-dsl-leaves#11:T008", "dzackgarza/ai#84:T004", "dzackgarza/ai-review-ci#573:T009", "dzackgarza/ai-review-ci#573:T010"]
    requirements = ["FR-005", "FR-006", "FR-007"]
    evidence = {"pending": "Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Record each run and each request to a backend. Role: integration. Items: `001.map`, `001.compose`, `001.evaluate`. Agent: frontier. Proves: the time of one request to an engine is read from the published history. Full text: [records/later.md](records/later.md), section T003."
    acceptance = "- `just test-file backends/sage_backend.py tests/test_feedback_history.py::test_current_native_call_history` prints `1 passed`.\n- `just timing-history test-file` lists this run after the next commit through the workflow.\n- `just conformance` prints the same lines as before the commit.\n- `just test-commit` exits 0."

### Unit 5: T600
Paths: tests/test_feedback_history.py, records/timing/**
Budget: 3h
- [ ] T600 id = "T600"
    order = 4
    prerequisites = ["T003"]
    requirements = ["FR-006", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare the published history of two revisions. Role: test. Agent: weaker. Proves: failed, interrupted and successful runs are published once and with their cause. Full text: [records/later.md](records/later.md), section T600."
    acceptance = "- `python3 -m pytest -q tests/test_feedback_history.py::test_current_history_tuple_identity` prints `1 passed` in a clone in which no test was run.\n- `just timing-history test-push` lists one run for each of the two commits.\n- `just test-ci` exits 0."

<!-- itree-task-document:v1:end -->
