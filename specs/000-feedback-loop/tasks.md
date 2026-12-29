<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for native development feedback (dzackgarza/lean-cas-dsl-leaves#10)

- **Feature:** `000-feedback-loop`
- **Workflow:** `owner-sdd`

## Milestone v1.3: One backend, one test, one command
- **Deliverable:** A command that runs one test case against one real backend process, and commit and push checks that run these cases on exactly the committed content.
- **Inspect:** ``just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection` prints `1 passed`; after `finite_cardinal(int(c))` is replaced by `finite_cardinal(int(c) + 1)` in `backends/sage_backend.py` the same command fails and shows that the set {0, 1, 2} was expected to have 3 elements and was given 4.`
- **Acceptance:** `just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input`
- **Budget:** 5h

### U01 (T001) — 3h [frontier]
Paths: justfile, backends/engine_python.py, tests/leaf_process.py, tests/conftest.py, tests/focus.tsv, tests/test_feedback_invocation.py, tests/conformance/run.py, CONTRIBUTING.md, specs/000-feedback-loop/**
- [ ] T001 Run one test case against the process that the manifest names. Role: leaf. Agent: frontier. Proves: a change of a backend is seen in the reply of the real process within a minute. Full text: [records/v1.3.md](records/v1.3.md), section T001. *(after: dzackgarza/lean-cas-dsl-leaves#11:T009)*
  - Acceptance: ```console
$ just setup && just test-file backends/sage_backend.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection
...
1 passed in ...
$ just test-file backends/no_such_file.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection; echo $?
...
2
$ python3 -m pytest -q tests/test_feedback_invocation.py; echo $?
7 passed in ...
0
```

`just conformance` prints the same lines as before the commit, and `just test-commit` exits 0.

### U02 (T002) — 2h [frontier]
Paths: justfile, scripts/check_committed.sh, tests/test_feedback_hooks.py, CONTRIBUTING.md, specs/000-feedback-loop/**
- [ ] T002 Check the staged content and the outgoing commits. Role: leaf. Agent: frontier. Proves: the content that is tested is the content that is committed or pushed. Full text: [records/v1.3.md](records/v1.3.md), section T002. *(after: T001)*
  - Acceptance: ```console
$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_staged_broken_binding_is_selected
...
1 passed in ...
$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input
...
1 passed in ...
$ git add -A && just test-commit; echo $?
...
0
```

## Milestone v1.18: The complete check of the backends in CI
- **Deliverable:** A CI run that starts the real engines, sends requests through the contract, and states what it did and did not establish.
- **Inspect:** ``gh run view --log` of the last run on `main` ends with the table of the recipe `test-ci`, with one row for each of the steps syntax, manifest, rules, requests, scenarios and tests, and with the sentence that says what this run does not decide.`
- **Acceptance:** `just test-ci`
- **Budget:** 2h

### U03 (T004) — 2h [weaker]
Paths: justfile, .github/workflows/ci.yml, scripts/ci_summary.py, tests/ci/**, README.md
- [ ] T004 Run the real engines in CI with the same commands as at the desk. Role: integration. Agent: weaker. Proves: a wrong backend cannot pass CI, and CI does not claim more than it checked. Full text: [records/v1.18.md](records/v1.18.md), section T004. *(after: T001, T002, dzackgarza/lean-cas-dsl-leaves#11:T008)*
  - Acceptance: - `python3 -m pytest -q tests/ci` ends with `4 passed`.
- `just test-ci` exits 0, and its table has six rows with 0 failures and a positive number of cases in each.
- After the push, `gh run list --commit "$(git rev-parse HEAD)" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`.

## Milestone v2.17: Timing records of every run of this repository
- **Deliverable:** Every setup, test, hook and CI run of this repository leaves one record in the shared format, with one child for each backend process that it started, and the published records are compared from a fresh clone.
- **Inspect:** ``just timing-history test-file` prints one line for each recorded run of `just test-file` with its revision, result and duration.`
- **Acceptance:** `just test-ci`
- **Budget:** 7h

### U04 (T003) — 4h [frontier]
Paths: justfile, tests/conftest.py, tests/leaf_process.py, tests/test_feedback_history.py, .github/workflows/ci.yml, CONTRIBUTING.md, records/timing/**
- [ ] T003 Record each run and each request to a backend. Role: integration. Items: `001.map`, `001.compose`, `001.evaluate`. Agent: frontier. Proves: the time of one request to an engine is read from the published history. Full text: [records/later.md](records/later.md), section T003. *(after: T001, T002, T004, dzackgarza/lean-cas-dsl-leaves#11:T008, dzackgarza/ai#84:T004, dzackgarza/ai-review-ci#573:T009, dzackgarza/ai-review-ci#573:T010)*
  - Acceptance: - `just test-file backends/sage_backend.py tests/test_feedback_history.py::test_current_native_call_history` prints `1 passed`.
- `just timing-history test-file` lists this run after the next commit through the workflow.
- `just conformance` prints the same lines as before the commit.
- `just test-commit` exits 0.

### U05 (T600) — 3h [weaker]
Paths: tests/test_feedback_history.py, records/timing/**
- [ ] T600 Compare the published history of two revisions. Role: test. Agent: weaker. Proves: failed, interrupted and successful runs are published once and with their cause. Full text: [records/later.md](records/later.md), section T600. *(after: T003)*
  - Acceptance: - `python3 -m pytest -q tests/test_feedback_history.py::test_current_history_tuple_identity` prints `1 passed` in a clone in which no test was run.
- `just timing-history test-push` lists one run for each of the two commits.
- `just test-ci` exits 0.
