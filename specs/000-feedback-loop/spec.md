# Feature Specification: Development feedback loop for the computational leaves

**Feature directory**: `specs/000-feedback-loop`
**Implementation**: the [receiving tasks](tasks.md) must assign T001/T002/T004 to focused invocation, hooks and current-core CI before cas-dsl T172. T001 consumes the actual QC T009 selected-core timing/publication release before the first real core checks. T003 retains complete all-profile followthrough using that same route; its unrelated profiles do not block the core. These are required implementations, not evidence of completed task rows.
**Status**: Baseline specification of the existing loop and its unmet requirements
**Governing authority**: the [cas-dsl kernel constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) (§VII, *Simplicity and fast feedback serve mathematical correctness*) governs this repository; [AGENTS.md](../../AGENTS.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md) record that this repository has no constitution of its own. The ecosystem-wide five-layer workflow is owned by [cas-dsl#16](https://github.com/dzackgarza/cas-dsl/issues/16). This spec states how that workflow applies to the leaves and what the repository does today. It is the one feedback-loop specification for this repository and is not a category directory; category directories begin at `001-sets`.

## Current state (measured from the repository at the commit that added this spec)

- `just test`, `test-commit`, `test-push` and `test-ci` are one private recipe body: `python3 -m json.tool leaves.json`, `python3 -m py_compile backends/*.py`, and a grep that rejects `CasElaborator` or `tests/acceptance` references in `backends/`. CI (`.github/workflows/ci.yml`) runs `just test-ci` on Ubuntu without any engine installed.
- The repository has no test directory and no public focused recipe. `just --list` shows only `default`.
- No check launches a registered backend program, sends it a request through the published contract, or exercises a returned value or map. The gate therefore establishes manifest JSON syntax, Python byte-compilation and one boundary-hygiene rule; it establishes no computational behavior.
- Independent literal mathematical acceptance is owned by the common kernel (AGENTS.md step 4; CONTRIBUTING INP001). The `specimens/` packages are deliberately bad replacement leaves for kernel protocol controls; they carry no tests or oracle.
- No timing history is recorded for any recipe.

## User Scenarios & Testing

### User Story 1 — Focused leaf feedback while wiring a native computation (Priority: P1)

An agent implementing a declared port in one backend file (for example `backends/sage_modules.py`) needs, within seconds, the actual result of invoking that one registered computation through the published contract on one concrete admitted input, with its full reply and any subsequent use of the returned map, before editing again.

**Why this priority**: cas-dsl#16 identifies a slow or absent edit-to-result loop as the cause of the October 21–28 stall (lean-cas-dsl#73). The leaves are where native engine calls are wired; today an engine-call error is only discoverable through the kernel.

**Independent Test**: Introduce a deliberate wrong-port binding in one backend, run the focused selector on that backend file and one exact case, and observe a red result naming the port and the native failure; restore the binding and observe green. *Current state: not met — no focused selector exists.*

**Acceptance Scenarios**:

1. **Given** one backend file and one exact case, **When** the public focused selector runs, **Then** it launches only that leaf through the published contract binding, sends the one request, reports the full reply or failure, and finishes within the 60 s default bound.
2. **Given** a missing file, a directory, several files, a pattern or a selector matching zero cases, **When** the selector runs, **Then** it fails and says why; it never reports green for zero executed cases.
3. **Given** the case requires an engine (Sage, GAP, Oscar) that is not installed in the selected interpreter, **When** the selector runs, **Then** it fails as an environment failure distinct from a mathematical or protocol failure (see issue #10 for interpreter selection).

### User Story 2 — Bounded hook gates that report what they check (Priority: P1)

A committer needs `test-commit` to check the staged index and `test-push` the outgoing refs, cheaply and with an honest description of what was checked.

**Independent Test**: Stage a backend file containing a syntax error but leave the working tree correct; `test-commit` fails. Stage a correct file with a broken unstaged edit; `test-commit` passes. *Current state: not met — both recipes check the working tree, not the index or outgoing diff.*

### User Story 3 — CI states its scope (Priority: P2)

A reviewer reading a green CI run needs to know that it covers manifest syntax, byte-compilation and hygiene only, and that computational correctness is established by the kernel's acceptance run against these leaves.

**Independent Test**: Read the CI log; it names the checks performed. *Current state: met in substance (the recipe lines are echoed), with no statement that no computation ran.*

## Independent workflow ownership (superseding owner directives)

All preparation and every focused, commit-time, push, broader, conformance,
export and independent acceptance invocation are owned exclusively by the
authorized Spec Kit/QC workflow, including the first invocation. The native
adapter implementer receives the actual mathematical/interface obligation and
opaque authorized diagnostics, not evaluator sources, case selection, test
runners, fixtures, expected results or scoring. The existing workflow's
evaluator workspace isolation and role-scoped permissions must enforce this;
a prose injunction is not a substitute for isolation. The independently
allocated planning/acceptance owners supply the exact selected case and
expectations to the evaluator. Preserve complete first-use and constituent
recording, timing, setup, failure and nested invocation requirements at the
actual workflow boundaries. AI/QC supplies the existing shared mechanism;
ai#102/#119/#120/#134 supersede earlier manual focused-check language.
There is no pre-hook or emergency manual-test exception.

## Requirements

### Functional Requirements

- **FR-001** The repository MUST provide exactly the public focused selectors required by cas-dsl#16 Layer 1 (`test-file FILE [CASE]` or an equivalent `check-file FILE`), each with a `[doc(...)]` line; every other recipe stays private (justfile skill in `dzackgarza/ai`). *Current state: not met.*
- **FR-002** The focused selector MUST exercise the actual registered program through the published leaf-contract binding (MTH001, ENG002), not a direct call into backend internals and not a kernel acceptance fixture (INP001: no provider may import acceptance fixtures or recognize test inputs). The input is an admitted value of the declared input form chosen by the leaf developer. *Current state: not met.*
- **FR-003** The focused selector MUST be bounded at 60 s by default, kill the process group on timeout, and preserve stdout, stderr, exit status, elapsed time, the exact selector and the tested revision. *Current state: not met.*
- **FR-004** `test-commit` MUST check only the staged index and `test-push` only the outgoing committed refs, using the shared hook input/base contract in `ai-review-ci`, and both MUST stay within their tier budgets; neither may run a full engine suite, an install or an engine build. *Current state: not met — both run the working-tree gate. They are cheap, so the budget part is met.*
- **FR-005** Preparation (engine installation, the OpenMath OS worker tools via `setup-openmath-os`, contract binding installation) MUST stay in private preparation recipes and MUST NOT run inside a focused or hook check. *Current state: met — `setup-openmath-os` is separate and private.*
- **FR-006** The CI gate MUST report what it establishes, and MUST NOT be described anywhere as evidence of computational correctness. *Current state: partially met (see US3).*
- **FR-007** From the first actual feedback execution, use the shared
  [AI feature000](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/spec.md) timing contract and
  [QC feature000 T009](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md) complete selected-core release.
  T001 consumes the exact producer revisions before initial setup/checks;
  T009 requires AI T001 and QC T001/T002/T003/T006/T008, implemented separately
  against existing native fixtures, without waiting for these leaves.
  Capture actual Python/Sage/libgap preparation, tests, fixtures, primitive and
  constructor/map calls, returned-map continuations, nested public services
  and hook/CI work with run/parent/child, revision/dirty-input, environment,
  operation/input, duration and outcome. Preserve native statuses and existing
  bounds; preparation remains outside focused/hooks. Reuse the shared recorder,
  never a local timing system. Normal authorized publication carries finalized
  history in `records/timing/` at a finite evidence cut; later hook events remain
  durable pending for the next publication. The recorder never commits/pushes,
  fabricates nested events or reruns work to publish them. A fresh checkout
  must retain those records after ignored captures/CI artifacts are unavailable.
  Raw transport logs remain separate. T003 consumes QC T010 and AI T002–T003's
  complete all-profile handoff through the same route, preserving first-core
  coverage. [ai#84](https://github.com/dzackgarza/ai/issues/84) is source history,
  not an unresolved location choice or a substitute for implemented producers.
  *Current state: not met; the old shared local hook/pytest timers do not prove
  revision-correlated, constituent, repository-carried history.*

### Key Entities

- **Leaf**: an implementation of a category/version; a backend program may implement several leaves and each registration names a port.
- **Focused case**: one exact admitted request to one registered port of one leaf.
- **Tier**: edit, commit, push, CI, review, as tabled in cas-dsl#16 §3.

## Timing triage

For any observed timing problem, first measure and retain the shared
[runbook's](https://github.com/dzackgarza/ai/blob/7c57ecc7b8669ebaa945657e5e60df0f0761d3fb/spec-kit/workflows/README.md) triage burndown table before optimizing. Record the
operation, cost per call, every actual multiplicative factor, aggregate cost,
priority, proposed remedy and remaining measured cost. Price calls, examples,
fixtures, repetitions and nested work using their real multiplicities.
Consider both small costs that compound and individually large costs; choose
the remedy from this table and update its measured remainder afterward.
A focused-bound violation is not the only timing problem covered. Use the
shared timing records already required by FR-007 and preserve mathematical
acceptance; this adds neither a separate recorder nor an invented runtime target.

## Success Criteria

- **SC-001** A deliberate wrong binding in one backend is reported by the focused selector in under 60 s with the port and native error named (US1 Independent Test).
- **SC-002** No hook or CI recipe reports success for an empty selection or an unstaged-only defect (US2).

## Assumptions

- The Layer 1 selector's exact names and argument forms are decided under cas-dsl#16 for the whole ecosystem; this spec adopts that decision rather than choosing one locally.
- Numerical acceptance continues to use actual registered leaves driven by the kernel; the focused selector is development feedback, not acceptance (cas-dsl#16 §5).

## Open decisions

- Focused selector design and shared runner: [cas-dsl#16](https://github.com/dzackgarza/cas-dsl/issues/16).
- Sage interpreter selection used by any engine-backed check: [#10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10).
- Shared timing implementation and publication: [AI feature000](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/spec.md)
  and [QC feature000](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md), with the actual receiving releases in
  FR-007. The former [ai#84](https://github.com/dzackgarza/ai/issues/84) conflict
  remains provenance; it is not permission to omit first-run history.
