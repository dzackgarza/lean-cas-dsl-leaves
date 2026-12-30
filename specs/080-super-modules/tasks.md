# Tasks: Super modules and signed tensor

> **These tasks are not implemented from this file.** The work on this category is in the generated tasks of the features [094](../094-version-2/spec.md), [095](../095-version-3/spec.md), [096](../096-version-4/spec.md) and [097](../097-version-5/spec.md), one task for each group of catalogue items. The records below are kept because they name the engine routines, the bindings and the hand-computed cases of this category, which a generated task uses as its source. The old tasks of the other repositories that they cite are listed with their successors in [earlier-task-records.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md) of cas-dsl and in the files `replaced-tasks.md` of lean-categories.

**Owner:** a separate native implementer in lean-cas-dsl-leaves. Follow the
[shared task rules](../README.md#implementation-task-rules), this category's
[specification](spec.md) and [native research](research.md). Formal and contract
work uses separate implementers at the exact receiving tasks below.

**Gate:** all full-version tasks require [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The [minimal witness](../089-core-transport-witnesses/tasks.md) does not close
these tasks. Reuse valid code; a wholly formal/derived interface needs no
fabricated native port. Each version owes every API row through that version
on that port's declared admitted inputs, plus the per-port extensions
explicitly required by the version, not only the operations named below.

## Version tasks

The independently fixed inputs and expected equations below are authored
planning requirements, not observed native outputs or protected CAS fixtures.
The assigned implementer writes each named ordinary public-contract case
before its affected native implementation, then runs that exact node through
feature000 T001's existing focused route and the actual registered process.
The fixed samples separate wrong endpoints, maps and admission decisions;
they do not prove the unbounded declared domain. The selected algorithm and
binding correspondence must establish that complete domain as specified below.
Complete version qualification stays at the release milestone, while each
working-step command selects only its fixed case on the prepared tuple.

## Version 0

**Domain:** Finite free modules with selected even and odd components over the admitted commutative rings (including ℤ/2), finite free superalgebras with actual multiplication, and exterior algebra with parity grading. Retain the selected module/algebra tensor maps, not merely their dimensions or signed basis products. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T148](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`Super(Mod_R)@0`. **Formal implementer:** [009-algebraic-category-catalogue T156/T157/T158](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T156](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T157](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T158](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#080-super-modules-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#080-super-modules-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#080-super-modules-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SuperModules.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Retain the selected parity and use homogeneous decomposition to apply the Koszul sign. The symmetry is an actual map between the selected tensors, and an even map must preserve parity independently of any native parent grading.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_080_super_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_080_super_modules_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Tensor parity is addition in ℤ/2; symmetry is the actual even arrow M⊗N→N⊗M between the selected tensors, on homogeneous tensors (-1)^{ij} times the swap, extended over the selected summands. It is natural in even factor maps, involutive under reversing factors, and satisfies the symmetric monoidal coherence laws. In superalgebras signed tensor multiplication is (a⊗b)(c⊗d)=(-1)^{deg(b)deg(c)}ac⊗bd. Supercommutativity here is the commutative-algebra-object law in this symmetric monoidal category: xy=(-1)^{ij}yx. This implies 2x²=0 for odd x, not x²=0 over an arbitrary coefficient ring. The alternating refinement additionally requires odd squares to vanish; exterior algebras satisfy this by their defining quotient. Neither property creates a duplicate graded-algebra construction.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** For odd generators e,f overZ, symmetry sends e tensor f to -f tensor e; the odd-odd tensor is even and its even projection is nonzero. Applying the reverse symmetry returns the original tensor.

**Single-request working case to implement:** `tests/public_contracts/test_080_super_modules_v0.py::test_working_constructor`. Construct the tensor of the two prepared odd rank-one ZZ-modules once. Its retained parity projection places e⊗f in the even component and preserves that nonzero point. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_080_super_modules_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [025-modules-r T001](../025-modules-r/tasks.md), [025-modules-r T002](../025-modules-r/tasks.md), [075-associative-unital-algebras T001](../075-associative-unital-algebras/tasks.md), [078-graded-modules T001](../078-graded-modules/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `Super(Mod_R)@0`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** implement the actual selected native routines and comparisons in [research.md](research.md), preserving every required result field.
  **After:** cas-dsl T172 and formal constructor/input child [T156](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_080_super_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_080_super_modules_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Tensor parity is addition in ℤ/2; symmetry is the actual even arrow M⊗N→N⊗M between the selected tensors, on homogeneous tensors (-1)^{ij} times the swap, extended over the selected summands. It is natural in even factor maps, involutive under reversing factors, and satisfies the symmetric monoidal coherence laws. In superalgebras signed tensor multiplication is (a⊗b)(c⊗d)=(-1)^{deg(b)deg(c)}ac⊗bd. Supercommutativity here is the commutative-algebra-object law in this symmetric monoidal category: xy=(-1)^{ij}yx. This implies 2x²=0 for odd x, not x²=0 over an arbitrary coefficient ring. The alternating refinement additionally requires odd squares to vanish; exterior algebras satisfy this by their defining quotient. Neither property creates a duplicate graded-algebra construction.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T002](../025-modules-r/tasks.md), [075-associative-unital-algebras T002](../075-associative-unital-algebras/tasks.md), [078-graded-modules T002](../078-graded-modules/tasks.md), [080-super-modules T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Check naturality under actual even exterior-algebra maps and signed multiplication. In characteristic2 the sign disappears, while exterior odd squares still vanish by their quotient. The finite supercommutative algebra F2[t]/(t³),t odd, has nonzero even t² and is not alternating.

**Single-request working case to implement:** `tests/public_contracts/test_080_super_modules_v0.py::test_working_action`. Apply the actual super symmetry once to e⊗f over ZZ. Require−f⊗e in the exact reversed tensor object; the reverse composite and characteristic-two cases remain full milestones. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_080_super_modules_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `Super(Mod_R)@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T157](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/080-super-modules/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_080_super_modules_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_080_super_modules_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [080-super-modules T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain all original finite-free parity tensors, both inverse composites, exterior comparisons and characteristic-two cases. Reject a parity-changing linear map; supercommutativity alone cannot force odd squares to vanish over every coefficient ring.

**Mandatory release identity control:** implement `tests/public_contracts/test_080_super_modules_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_080_super_modules_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_080_super_modules_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the tensor of the two prepared odd rank-one ZZ-modules once. Its retained parity projection places e⊗f in the even component and preserves that nonzero point. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_080_super_modules_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `Super(Mod_R)@0`.
  **After:** T001, T002, the exact formal law/release child
  [T158](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T148.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T148 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
