# Tasks for [native development feedback](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10)

This file is an [itree v1 task document](https://github.com/dzackgarza/itree/blob/e32c566/src/itree/tasks.py). The `prerequisites` of each record are the tasks of this repository that precede it: the tasks that its description names as inputs or as earlier work, and the tasks that precede it through a task of another repository in the [checked core dependency graph](https://github.com/dzackgarza/cas-dsl/blob/a733e94c91436a0536306de3338f32952aab20d6/specs/001-categorical-research-language/core-dependencies.dot). Prerequisites at other repositories stay in the description and in that graph. Run `speckit-flow assign dzackgarza/lean-cas-dsl-leaves` in this checkout: it gives the first ready unit and its start command. The title names the owning issue of the first unfinished unit. [#10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10) owns T001. [#12](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/12) owns T002, T004 and T003. When #10 closes, the planner changes the title to #12; task IDs, order and records stay the same.

Use the sole [feedback specification](spec.md) and existing shared ecosystem
tools. A separately assigned native-repository implementer owns these four
complete tasks. No recorder, runner framework or independent mathematical
answer source is added. Initial089 T001 already adopts the published QC009
ingress before its first check; its setup is observed by the released outer
interface. These tasks complete the actual local adapter, hooks, CI and
full-profile integration without a prerequisite on their own future consumers.

<!-- itree-task-document:v1:start -->
### Unit 1: T001

Paths: justfile, backends/engine_python.py, leaves.json, tests/conftest.py, tests/test_feedback_invocation.py, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

**Focused working-step command before the adapter exists:** `ai-test-focus --runner pytest --python /sage/.venv/bin/python3 --file tests/test_feedback_invocation.py --case test_manifest_argv_explicit_selection --timeout 60` on the actual prepared tuple; thereafter `just test-file backends/sage_set_limits.py tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection`. Before T002 publishes the focused hook integration, run this shared command directly and preserve the unchanged then-existing normal commit gate. After T002, that gate selects this exact case.

- [ ] T001 id = "T001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#11:T001"]
    requirements = []
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Publish the complete local focused/launch capability with exact grammar `just test-file BACKEND_FILE TEST_FILE::EXACT_CASE`. Reuse the released `ai-test-focus` pytest route in the thin justfile adapter: one actual backend file, one exact existing test node, complete output/status, selected public port and tested revision, elapsed time,60-second bound, process-group termination and nonzero-test enforcement. Invalid, empty, ambiguous, zero-test, skipped-only or non-serving selections fail. Bind each case to the intended manifest backend/file and exact public port; this is test configuration, not another mathematical registry. **After:** actual contract002 T007 complete initial generic binding, leaves089 T001's actual primitive port and first-use ingress adoption, and the published AI000 T001/QC000 T009 tuple. Neither full contract002 T003/T006, CAS T162/T172 nor notebook qualification is an input. **Complete issue10 native capability:** preserve the manifest executable and ordered argv exactly through the shared runner and existing launcher. A supplied CAS_SAGE_PYTHON or CAS_GAP_PYTHON is one explicit executable path, not shell-split arguments; an invalid explicit choice fails even if another working interpreter is on PATH. Do not import an ambient engine before applying exclusive explicit selection. A classic `sage -python` prefix is a valid ordered manifest vector, not a second value hidden in an executable variable. Qualify the actual modular capable Python leaf entry and the classic capable Python/ordered Sage launch form using real handshake, registered primitive and later returned-map invocation. Preserve missing aggregate versus nested dependency ImportError distinctions and startup/configuration, unavailable environment, protocol and mathematical failure boundaries. Missing executable, Python without Sage and an exit0 process that never serves reject. Record actual executable/argv, engine path/version and process identity. No installation or engine build occurs inside a focused check. **Fixed working control:** one prepared modular launch with an explicit valid engine path preserves the two ordered manifest arguments, including an argument containing spaces. Invoke its actual registered finite-map composition from089 T001 once and apply the retained map at α, requiring s at its actual selected codomain; preserve the exact executable/argv and mathematical endpoint/result. Invalid explicit selection without ambient fallback is a separate mandatory full-capability control. The other advertised forms and timeout/error cases are mandatory at the complete capability milestone, not silently dropped to fit this focused case. **Complete local feedback acceptance:** deliberately break the native binding and observe the same admitted public case fail; restore it and observe that case and returned-map continuation pass. Exercise timeout, process-group cleanup and selector negatives. Reuse089 T001's shared recorder adoption at Python/Sage/libgap preparation, focused, hook and CI callers, retaining every actual fixture/construction/primitive/map, returned-map and nested service/engine event, failure/interruption and two source/input revisions. Publish normalized `records/timing/` through the ordinary authorized finite cut, verify fresh-checkout reading and retain later hook events as durable pending records. Raw logs remain separate; no recorder commits or pushes autonomously. **Publication and consumers:** after all native capability controls, publish its exact manifest/binding/invocation tuple through unchanged `just test-push`. CAS T162 consumes it for the first real runner and T171 for focused feedback. Full issue10 closure additionally requires the separate actual CAS T162/T173 launcher results and [Notebook002 T001](https://github.com/dzackgarza/lean-jupyter-kernel/blob/main/specs/002-cas-public-session/tasks.md) installed-kernel receiver on the same command/ordered-argv interface. A harness-only pass does not claim those consumer paths complete, and those later consumers are not prerequisites of this native producer."
    acceptance = "The complete requirement in the description."

### Unit 2: T002

Paths: justfile, tests/test_feedback_hooks.py, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

**Single-request working case to implement:** `tests/test_feedback_hooks.py::test_staged_broken_binding_is_selected`. Preparation supplies an isolated index with the selected broken native binding and a correct working-tree copy; that isolated fixture maps the changed backend to089 T001's actual test_finite_map_composition case. Invoke the actual staged hook once and require the selected native case to fail at that index revision; do not run a second corrected revision inside this working case.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/test_feedback_hooks.py::test_staged_broken_binding_is_selected`, selected by `just test-commit` after this unit's hook integration exists, without setup/build.

**Complete hook milestone:** the entire `tests/test_feedback_hooks.py::test_index_is_the_test_input` staged-broken/staged-correct/outgoing matrix below remains mandatory.

- [ ] T002 id = "T002"
    order = 1
    prerequisites = ["T001"]
    requirements = []
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Apply the existing shared index/outgoing-ref hook input contract to `test-commit` and `test-push`. **After:** T001's complete native invocation capability. **Fixed control:** stage a broken selected binding while keeping the working tree correct and require the actual staged check to fail; stage the correction while leaving a broken working copy and require the staged check to pass. The full hook milestone also tests an outgoing commit differing from both working tree and index, requiring the outgoing-ref check to inspect exactly that commit. Preserve native stdout/stderr/status and shared recording throughout. Reuse shared hooks; never install, synchronize or build an engine inside either gate. **Acceptance:** all original staged/worktree/outgoing controls pass on the real native selector, then unchanged `just test-push` qualifies the actual outgoing revision. **Consumers:** CAS T171 and laterT056. This complete core engineering task does not wait for T172."
    acceptance = "The complete requirement in the description."

### Unit 3: T004

Paths: .github/workflows/ci.yml, justfile, :(glob)tests/**, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_core_transport.py::test_pointed_swap_map`, selected by `just test-commit` on the prepared tuple. Reuse089 T003's single admitted swap between the prepared a-marked and b-marked two-point objects; invoke its retained underlying map at a and require b at the exact target. The complete `tests/public_contracts/test_core_transport.py::test_pointed_constructor_and_maps` matrix and clean CI run remain mandatory milestones.

- [ ] T004 id = "T004"
    order = 2
    prerequisites = ["T001","T002","dzackgarza/lean-cas-dsl-leaves#11:T001","dzackgarza/lean-cas-dsl-leaves#11:T002","dzackgarza/lean-cas-dsl-leaves#11:T003"]
    requirements = []
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Complete current-core real native CI using the same selector and actual staged/outgoing input contract. **After:** T001/T002,089 T001–T003 and contract002 T003's real compatible conformance. Preparation is outside focused checks and observed from its actual start. **Acceptance:** clean CI exercises the actual registered interpreter, generated primitive signatures, finite constructors and later returned maps, while separately naming syntax/manifest/hygiene checks. Empty or ambiguous selectors fail; the deliberately wrong binding is red and its correction green on unchanged admitted inputs. Missing interpreter is an environment failure. Run the same generic harness on the completed core tuple without representation-specific answer logic or old-leaf changes for extensions. Keep complete output, scope, tested revision, actual status, elapsed time and shared normalized history. `just test-push` and the actual outgoing-revision CI run qualify the milestone. **Consumer:** CAS T171; T003 reuses this CI and retains its broader all-profile obligation. Neither T172 nor fullQC010 is an entry condition."
    acceptance = "The complete requirement in the description."

### Unit 4: T003

Paths: .github/workflows/ci.yml, justfile, tests/conftest.py, tests/test_feedback_history.py, :(glob)specs/000-feedback-loop/**, :(glob)records/timing/**

**Single-request working case to implement:** `tests/test_feedback_history.py::test_current_native_call_history`. On the prepared current public tuple, invoke the registered finite-map composition from089 T001 once and apply its retained map at the supplied point α, requiring s at the exact codomain. Read that same call's real start/terminal/context through the released reader; no stored metadata record substitutes for the native invocation.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/test_feedback_history.py::test_current_native_call_history`, selected by `just test-commit`.

**Complete history milestone:** the full `tests/test_feedback_history.py::test_current_history_tuple_identity` check and complete two-revision/publication/history matrix remain mandatory.

- [ ] T003 id = "T003"
    order = 3
    prerequisites = ["T002","T004","dzackgarza/lean-cas-dsl-leaves#11:T008"]
    requirements = []
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Complete the original FR005–FR007 CI/recipe/timing integration. **After:** T002, T004's actual current-core CI, [AI000 T001–T003](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md) and [QC000 T001–T012](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md)'s complete published all-profile handoff. This includes QC T010's actual post-core Cargo prerequisite; it does not block T172. Separate AI/QC implementers supply the existing shared recorder/reader/publication interface; this implementer consumes their actual released tuple. **Complete milestone:** exercise the actual focused/protocol/hook/CI, setup/build/fixture/construction/nested paths, including failed and interrupted work and two source/input revisions. CI reports its actual syntax/manifest/hygiene and native invocation scope without claiming independent CAS mathematical acceptance. Preserve exact native outcomes, run/parent/child/process identity, source/dirty input, environment, operation/input and actual intervals. Apply the full shared timing rule at the existing callers and publish normalized history through the normal authorized finite cut; the fresh-checkout reader must compare every required observation without ignored files or expired artifacts. Later publication-hook observations remain durable pending records. No second recorder or archival subsystem is introduced. T001's selected core capability and T004's CI do not complete this broader obligation. **Publication:** unchanged `just test-push` and the actual published CI run/history qualification, outside focused hooks. **Consumer:** CAS T056 full delivery integration after the core, with exact producer revisions. ai#84 remains observed policy evidence, not an external task substitute."
    acceptance = "The complete requirement in the description."
<!-- itree-task-document:v1:end -->
