# Tasks: native development feedback

Use the existing [feedback specification](spec.md) and shared ecosystem tools.
Assign a separate leaf-repository implementer; no private review service,
test runner framework or mathematical acceptance oracle is added here.

### Unit 1: T001

Paths: justfile, backends/engine_python.py, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

- [ ] T001 Implement the specified exact-file/exact-case focused selector in
  `justfile` using the published contract binding and actual registered native
  process. Preserve stdout/stderr, exit status, selected port, tested revision
  and elapsed time; bound the call at 60 seconds, kill the process group on
  timeout and reject empty, invalid or ambiguous selectors. Select the actual
  native interpreter under the existing leaf issue #10 requirements; an absent
  engine is an environment failure, distinct from a mathematical or protocol
  failure, and preparation remains outside the check. **After:** contract 002
  T003 and leaves 089 T001's real candidate port, plus the actual
  [QC feature000 T009](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md) core-ready tuple before any initial
  setup/check. Its separate AI/QC implementers complete AI T001 and QC
  T001/T002/T003/T006/T008 first, using existing native fixtures rather than
  depending on this leaf. Integrate their shared recorder/reader/publication
  at the existing Python/Sage/libgap preparation, focused, hook and CI owners.
  Preserve actual fixture/construction/primitive/map/returned-map and nested
  service/engine events, including failure/interruption and two source/input
  revisions. Publish normalized history in `records/timing/` at the ordinary
  authorized finite evidence cut; verify fresh-checkout readability. Later
  hook events remain durable pending; no recorder commits/pushes. Raw logs
  remain separate. This is the selected-core receiving integration required
  by FR-007, not completion of T003's full-profile obligation. **Acceptance:** a deliberately wrong native binding fails
  through the protocol and the restored binding passes on the same admitted
  input, with returned-map invocation exercised. **Consumer:** cas-dsl T171;
  this task is part of the core and does not wait for T172.
  **Commit check:** `just test-commit` and the exact red/green/timeout/invalid
  selector controls above. **Milestone push check:** `just test-push`.

### Unit 2: T002

Paths: justfile, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

- [ ] T002 Apply the shared index/outgoing-ref hook input contract to
  `test-commit` and `test-push`, with no install or engine build inside either
  gate. **After:** T001's real focused invocation. **Acceptance:** the staged-broken/
  worktree-correct and staged-correct/worktree-broken controls in the spec
  behave as required; the outgoing-ref check examines its actual commit input,
  not unrelated working-tree files. Reuse the shared hook implementation.
  **Consumer:** cas-dsl T171's required core feedback and T056's full delivery
  integration. This independent engineering is prepared alongside the core
  and does not wait for T172.
  **Commit check:** `just test-commit` and both staged/worktree controls above.
  **Milestone push check:** `just test-push` on the actual outgoing commit.

### Unit 3: T003

Paths: .github/workflows/ci.yml, justfile, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

- [ ] T003 Align `.github/workflows/ci.yml`, recipe documentation and timing
  output with the executed scope specified in FR-005–FR-007. **After:** T002,
  T004's actual current-core CI,
  [ai feature000 T001–T003](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md)
  and [ai-review-ci feature000 T001–T010](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md).
  Separate ai and ai-review-ci implementers complete the shared timing rule,
  recorder coverage, durable publication and fresh-checkout handoff there;
  this leaf worker consumes their published revisions rather than implementing
  a competing timing system.
  **Acceptance:** CI names the actual syntax/manifest/hygiene or invocation
  checks it ran; it does not claim independent computational acceptance;
  private preparation stays outside checks. Apply that accepted shared timing
  contract and working recorder to the focused selector and hook gates.
  ai#84 is the observed source of the policy conflict, not a substitute for
  these receiving tasks. Independent feedback engineering proceeds under
  these producer dependencies alongside the core. T001 already receives the
  complete selected-core QC T009 route before the first actual checks; this
  all-profile followthrough neither waits for nor blocks T172 and does not
  justify another recorder or a local archival subsystem. T003 remains unchecked until its entire original scope
  is complete; T004 supplies only the separately required current-core CI.
  **Consumer:** cas-dsl T056's delivery integration after the core gate.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push`; validate actual CI scope and stored timing on that published run.

### Unit 4: T004

Paths: .github/workflows/ci.yml, justfile, :(glob)tests/**, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

- [ ] T004 Run the current core's actual native invocation checks in the
  existing CI workflow, using the same focused selector and staged/outgoing
  input contract as local gates. **After:** T001–T002, leaves 089 T001–T003
  and contract 002 T003's compatible real binding. Prepare the workflow
  alongside that first working slice. T001 already consumes the required
  selected-core QC T009 history/publication release; neither T172 nor the
  remaining full-profile timing release is an entry prerequisite. **Acceptance:** a clean CI execution
  exercises the actual registered native interpreter, generated primitive
  signatures, constructors and later invocation of returned maps, while
  naming its separate syntax/manifest/hygiene checks accurately. Empty or
  ambiguous selectors fail; an intentionally wrong binding is observed red
  and its correction green without changing the admitted input. An absent
  interpreter is reported as an environment failure. Private image/tool
  preparation remains outside the focused and hook checks. Run that same
  generic case harness on the completed current-core tuple before T171
  closes, without adding representation-specific acceptance logic or editing
  the frozen old leaf to accommodate an extension. Preserve stdout/stderr,
  scope, tested revision, exit status and elapsed time. These are native
  invocation and development-gate checks; cas-dsl retains its independent
  mathematical expectations. **Consumer:** cas-dsl T171; T003 reuses this CI
  instead of duplicating it. **Commit check:** `just test-commit` and the
  focused red/green/selector controls. **Milestone push check:** `just
  test-push` plus the actual CI run on that outgoing revision.
