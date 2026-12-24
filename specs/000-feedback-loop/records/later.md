# Milestone v2.17: Timing records of every run of this repository
Deliverable: Every setup, test, hook and CI run of this repository leaves one record in the shared format, with one child for each backend process that it started, and the published records are compared from a fresh clone.
Inspect: `just timing-history test-file` prints one line for each recorded run of `just test-file` with its revision, result and duration.
Acceptance: just test-ci

The recorder, the reader and the publication are not written here. The recorder and the reader are the release of ai-review-ci 000 T009 (`ai-review-ci timing-publish` and `tool-artifacts/scripts/pytest_history.py`), extended to all runners by its task T010. The publication is the native Git stage of the workflow of the repository `ai` (ai 000 T004), which copies the finished records of a clone into `records/timing/` and stages them. This repository adds no second recorder, parser, history store or publication, and no program that commits or pushes by itself.

A record contains the run, its parent and its children, the process id, the source revision and the state of the working tree, the environment and the versions of the interpreter and the engine, the operation and its input, a monotonic start and end, and the exit status. Work that was not executed is recorded as not executed. The recorder does not change the output, the exit status or the time limit of a run. A record says how long a computation took and how its process ended. It says nothing about the correctness of a value.

The mathematical tasks of this repository do not depend on this milestone.

## T003: Record each run and each request to a backend
Role: integration
Agent: frontier
Budget: 4h
Prerequisites: T001, T002, T004, 089 T008, ai 000 T004, ai-review-ci 000 T009, ai-review-ci 000 T010
Paths: justfile, tests/conftest.py, tests/leaf_process.py, tests/test_feedback_history.py, .github/workflows/ci.yml, CONTRIBUTING.md, records/timing/**
Requirements: FR-005, FR-006, FR-007
Catalogue items: 001.map, 001.compose, 001.evaluate
Proves: the time of one request to an engine is read from the published history

### Write

1. The recipes `setup`, `test-file`, `test-commit`, `test-push`, `test-ci`, `test` and `conformance` of `justfile` run under the shared recorder. The children of a run are: in `setup` the preparation of the contract checkout; in the test recipes the start of each backend up to its frame `ready`, each fixture, each test, and each request; in `test-commit` and `test-push` each selected case; in `test-ci` each of its six steps.
2. `LeafProcess.request` in `tests/leaf_process.py` reports each request to the recorder with the operation, the input form, a fingerprint of the arguments, start, end and the status of the reply (`ok`, `error`, `unsupported`, `suspended`). `$cas.discard` is reported in the same way. Without a recorder, for example when the class is used alone, the method behaves as before.
3. The private recipe `timing-history *WORDS` runs `uv run "$HOME/ai-review-ci/tool-artifacts/scripts/pytest_history.py" records/timing/ {{WORDS}}` and returns its exit status.
4. `.github/workflows/ci.yml` calls `just setup` and `just test-ci` as before. It uploads the records of the run as an artifact for download; no step commits.
5. `tests/test_feedback_history.py::test_current_native_call_history`. With the maps f: Fin 2 → Fin 3, 0 ↦ 2, 1 ↦ 0, and g: Fin 3 → Fin 2, 0 ↦ 1, 1 ↦ 1, 2 ↦ 0, the fixture `leaf` gets one request for the composite g ∘ f (`mor.sets.compose`). The test then applies the returned map at the points 0 and 1 (`mor.sets.apply`) and requires 0 and 1. After the end of the process it reads the record of this run through the shared reader. The record has one child for the process, with its arguments and the engine version of `ready`, and in it the three requests in this order with status `ok`; each interval lies in the interval of the process, and the intervals do not overlap. The values come from the engine and the durations from the recorder; the test writes neither into a file.
6. `CONTRIBUTING.md` gets the paragraph "Timing records": where the published records are, which stage publishes them, how they are read, and that the raw output of a run stays local and untracked.

### Accept

- `just test-file backends/sage_backend.py tests/test_feedback_history.py::test_current_native_call_history` prints `1 passed`.
- `just timing-history test-file` lists this run after the next commit through the workflow.
- `just conformance` prints the same lines as before the commit.
- `just test-commit` exits 0.

## T600: Compare the published history of two revisions
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T003
Paths: tests/test_feedback_history.py, records/timing/**
Requirements: FR-006, FR-007
Catalogue items: none, infrastructure
Proves: failed, interrupted and successful runs are published once and with their cause

### Write

1. At each of two commits whose files in `backends/` differ, run once: one case through `just test-file`, `just test-commit` on the staged files, `just test-push` on the outgoing commit, and the CI run of the push. At the first commit one more run of `just test-file` fails, on a copy of the repository in which `backends/sage_backend.py` has `finite_cardinal(int(c) + 1)`; at the second one more run is ended by `CAS_TEST_TIMEOUT=1` on a case that starts an engine.
2. Publish the records with the commit stage of the workflow. A record of the hook that publishes stays pending in the clone and appears with the next publication; it is not made by running the hook again.
3. `tests/test_feedback_history.py::test_current_history_tuple_identity` makes a fresh clone of the remote, reads `records/timing/` through the shared reader and requires for both commits and all four routes: the commit, the state of the working tree, the revision of the contract in `contract.pin`, the versions of the interpreter and of the engine, the operation and its input, the parent and the children, the duration and the exit status. One run is recorded as failed, with the values 3 and 4 in its output, and one as interrupted, with exit status 124. Each run occurs once. The test starts no backend and reads no untracked file.

### Accept

- `python3 -m pytest -q tests/test_feedback_history.py::test_current_history_tuple_identity` prints `1 passed` in a clone in which no test was run.
- `just timing-history test-push` lists one run for each of the two commits.
- `just test-ci` exits 0.
