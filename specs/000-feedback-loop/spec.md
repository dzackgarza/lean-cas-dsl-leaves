# Feature Specification: Development feedback loop for the computational leaves

**Feature directory**: `specs/000-feedback-loop`
**Implementation**: [tasks.md](tasks.md) and the task records in [records/](records/); the section [Order](#order) gives the milestones. A task counts as done by its commit and its checks, not by this text.
**Status**: Baseline specification of the existing loop and its unmet requirements
**Governing rules**: [AGENTS.md](../../AGENTS.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md) of this repository; it has no constitution of its own. This spec states how the workflow of edit, commit, push, CI and review applies to the leaves and what the repository does today. It is the one feedback-loop specification for this repository and is not a category directory; category directories begin at `001-sets`. A *client* is any program that starts a leaf and sends it requests of the published contract.
Authority: [#10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10) (T001, its completed correction T612 and the original T004 obligation); [#12](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/12) (T002 and T003); [#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11) (T042, which carries the original T004 acceptance); [#18](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/18) (the original T610 transport obligation, now implemented with the version 2 feedback loop).

## Current state (measured from the repository at the commit that added this spec)

The notes "Current state" in this document describe that commit. T001, T002 and T004 change what they describe; the records of these tasks state the result.

- `just test`, `test-commit`, `test-push` and `test-ci` are one private recipe body: `python3 -m json.tool leaves.json`, `python3 -m py_compile backends/*.py`, and a search that rejects references from `backends/` to the code or the tests of a client. CI (`.github/workflows/ci.yml`) runs `just test-ci` on Ubuntu without any engine installed.
- The repository has no test directory and no public focused recipe. `just --list` shows only `default`.
- No check launches a registered backend program, sends it a request through the published contract, or exercises a returned value or map. The gate therefore establishes manifest JSON syntax, Python byte-compilation and one boundary-hygiene rule; it establishes no computational behavior.
- Statements of mathematics that use several leaves are tested by the clients (AGENTS.md step 4; CONTRIBUTING INP001). The `specimens/` packages are deliberately bad replacement leaves that show how a client reacts to a violation of the protocol; they carry no tests or oracle.
- No timing history is recorded for any recipe.

## User Scenarios & Testing

### User Story 1 — Focused leaf feedback while wiring a native computation (Priority: P1)

An agent implementing a declared port in one backend file (for example `backends/sage_modules.py`) needs, within seconds, the actual result of invoking that one registered computation through the published contract on one concrete admitted input, with its full reply and any subsequent use of the returned map, before editing again.

**Why this priority**: the leaves are where native engine calls are wired; today an error in such a call is only discoverable through a client in another repository.

**Independent Test**: Introduce a deliberate wrong-port binding in one backend, run the focused selector on that backend file and one exact case, and observe a red result naming the port and the native failure; restore the binding and observe green. *Current state: not met — no focused selector exists.*

**Acceptance Scenarios**:

1. **Given** one backend file and one exact case, **When** the public focused selector runs, **Then** it launches only that leaf through the published contract binding, sends the one request, reports the full reply or failure, and finishes within the 60 s default bound.
2. **Given** a missing file, a directory, several files, a pattern or a selector matching zero cases, **When** the selector runs, **Then** it fails and says why; it never reports green for zero executed cases.
3. **Given** the case requires an engine (Sage, GAP, Oscar) that is not installed in the selected interpreter, **When** the selector runs, **Then** it fails as an environment failure distinct from a mathematical or protocol failure (see issue #10 for interpreter selection).

### User Story 2 — Bounded hook gates that report what they check (Priority: P1)

A committer needs `test-commit` to check the staged index and `test-push` the outgoing refs, cheaply and with an honest description of what was checked.

**Independent Test**: Stage a backend file containing a syntax error but leave the working tree correct; `test-commit` fails. Stage a correct file with a broken unstaged edit; `test-commit` passes. *Current state: not met — both recipes check the working tree, not the index or outgoing diff.*

### User Story 3 — CI states its scope (Priority: P2)

A reviewer reading a green CI run needs to know that it covers manifest syntax, byte-compilation and hygiene only, and that computational correctness is established by the tests that start the backends.

**Independent Test**: Read the CI log; it names the checks performed. *Current state: met in substance (the recipe lines are echoed), with no statement that no computation ran.*

## Requirements

### Functional Requirements

- **FR-001** The repository MUST provide one public focused command, `just test-file BACKEND_FILE TEST_FILE::CASE`: one existing file `backends/<name>.py` and one existing test function. It has a `[doc(...)]` line. The workflow runs the private `conformance` suite on all registered backends. Preparation and every other recipe stay private under the [Justfile rules](https://github.com/dzackgarza/ai/blob/main/opencode/skills/justfile/SKILL.md). *Current state: not met.*
- **FR-002** The focused selector MUST exercise the actual registered program through the published leaf-contract binding (MTH001, ENG002), not a direct call into backend internals and not a test file of a client (INP001: no provider may import acceptance fixtures or recognize test inputs). The input is an admitted value of the declared input form chosen by the leaf developer. The process is started with exactly the command and the ordered arguments of its entry in the manifest. `CAS_SAGE_PYTHON` and `CAS_GAP_PYTHON` each name one executable; an invalid value is an error and no other interpreter is used in its place. An unavailable engine, a violation of the protocol and a wrong value are reported as three different failures. *Current state: not met.*
- **FR-003** The focused selector MUST be bounded at 60 s by default, kill the process group on timeout, and preserve stdout, stderr, exit status, elapsed time, the exact selector and the tested revision. *Current state: not met.*
- **FR-004** `test-commit` MUST check only the staged index and `test-push` only the outgoing committed refs, using the shared hook input/base contract in `ai-review-ci`, and both MUST stay within their tier budgets. A check that reaches its limit prints "No result" and does not block; "No result" is never evidence. Neither may install or build an engine. *Current state: not met — both run the working-tree gate. They are cheap, so the budget part is met.*
- **FR-005** Preparation (engine installation, the OpenMath OS worker tools via `setup-openmath-os`, contract binding installation) MUST stay in private preparation recipes and MUST NOT run inside a focused or hook check. *Current state: met — `setup-openmath-os` is separate and private.*
- **FR-006** The CI gate MUST report what it establishes, and MUST NOT be described anywhere as evidence of computational correctness. *Current state: partially met (see US3).*
- **FR-007** (version 2) The times of preparation, tests, primitive calls and calls of returned maps are recorded with the shared recorder of
  [AI feature 000](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/spec.md) and
  [QC feature 000](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md), with run, parent, revision, environment,
  operation, input, duration and outcome, and are published in `records/timing/`.
  The repository has no recorder of its own. The recorder never commits, pushes, invents events or repeats work to publish them, and a fresh checkout can read the published records.
  T003 implements this. No task of version 1 waits for it: until then `just test-file` prints the elapsed time of each case, and the commit and push checks print what had no result. *Current state: not met.*

- **FR-008** The transport migration in this feature carries
  [version 2 FR-002](../094-version-2/spec.md#requirements). T610 retains the
  original obligation that claims stay truthful when backends and their
  clients move to the maintained message transport. The original owner is
  issue #18.

- **FR-009** A maintainer can trace each backend implementation to independent examples sealed before programming began. The integration workspace must refuse a pin whose held suite fails the [input checks](records/later.md#t611-bind-each-backend-change-to-independently-sealed-examples). Until the pin lands, native prerequisites keep the backend tasks unavailable.

### Key Entities

- **Leaf**: an implementation of a category/version; a backend program may implement several leaves and each registration names a port.
- **Focused case**: one exact admitted request to one registered port of one leaf.
- **Tier**: edit, commit, push, CI or review, each with its own time limit.

## Timing triage

For an observed timing problem, first write down the operation, the cost of one call,
every factor by which it is multiplied, the total and the proposed change, as the
[runbook](https://github.com/dzackgarza/ai/blob/7c57ecc7b8669ebaa945657e5e60df0f0761d3fb/spec-kit/workflows/README.md) describes. Small costs that are repeated often and single
large costs both count. Choose the change from this table and enter the measured
cost afterwards. A faster check never weakens a mathematical test.

## Order

| Task | Milestone | Result |
| --- | --- | --- |
| T001 | v1.1 | one case against one real backend process |
| T002 | v1.1 | commit and push checks test the committed content |
| T042, formerly T004 | 089 v1.18b | the real engines run in CI as part of the published backend qualification |
| T610, formerly 094 T610 | v2.17 | the backends and their test clients use the maintained transport |
| T003 | v2.17 | recorded and published times |

T001 runs on the [released cardinality backend](../../docs/releases/v1.2.md) from 089 T009. The contributor can test a wrong answer on that backend before implementing maps or sums.
T001 and T002 precede 089 T001, so that every later backend is written with them.

## Success Criteria

- **SC-001** A deliberate wrong binding in one backend is reported by the focused selector in under 60 s with the port and native error named (US1 Independent Test).
- **SC-002** No hook or CI recipe reports success for an empty selection or an unstaged-only defect (US2).

## Assumptions

- Clients test their own statements with the registered leaves; the focused selector is development feedback and does not replace these tests.
- An engine is available in the research image or through `CAS_SAGE_PYTHON` and `CAS_GAP_PYTHON`, whose value can be a script that starts the engine in a container.

## Settled questions

- The form of the focused command is that of FR-001. It uses `ai-test-focus` of ai-review-ci for the time limit, the process group and the rejection of empty and skipped selections.
- The interpreter of an engine is chosen by FR-002; T001 implements it.
- The recorder for times is that of FR-007 and belongs to version 2.
