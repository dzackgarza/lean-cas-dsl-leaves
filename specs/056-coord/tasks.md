# Tasks: Finite-rank coordinatized modules

**Owner:** a separate native implementer in lean-cas-dsl-leaves. Follow the
[shared task rules](../README.md#implementation-task-rules), this category's
[specification](spec.md) and [native research](research.md). Formal and contract
work uses separate implementers at the exact receiving tasks below.

**Gate:** all full-version tasks require [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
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

**Domain:** All finite-coordinate domains of IndexedCoord@0. Matrices are representations of the actual maps relative to two frames, including rectangular and zero-dimensional cases. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T102](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.coord@0`. **Formal implementer:** [005-catalogue-foundation-and-release T141/T142/T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
Its separate constructor/input task is [T141](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
map/action task is [T142](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and full-law release task is
[T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#056-coord-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#056-coord-a02). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Coord.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): the two-frame Hom-module comparison, matrix versus endomorphism determinant/trace and determinant-line map, intrinsic image rank on its admitted domain, independent change-of-frame equations and actual inverse comparisons The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Coordinates of f are e_N inverse∘f∘e_M; reconstruct f by the inverse comparison. Native matrix multiplication is valid only after matching the actual intermediate frame. Rectangular shape, scalar parent and column/row convention are part of every binding.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_056_coord_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_056_coord_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Use matrix multiplication for composition with matching selected intermediate frame, identity for endomorphism identity and actual basis comparison if the intermediate frames differ. For A=[f] in frames of M,N changed by B_M,B_N, retain comparison maps and A′=B_N⁻¹ A B_M; rank on its declared domain is invariant. Invertible matrix points represent actual isomorphisms with both maps. Square coordinate matrices have their own determinant/trace; intrinsic determinant/trace of finite locally free constant-rank endomorphisms are defined independently of a frame; computing their scalars by a coordinate matrix requires a common frame or its actual comparison (locally with descent if needed). For equal-rank finite locally free M,N the intrinsic map is ∧^n f:det M→det N; a scalar depends on the line trivializations unless the endpoints and frame comparisons identify them. For id_ℚ with source basis 1 and target basis 2 the matrix is [1/2] though intrinsic det and trace are 1.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Take M=Z² with shear frame e_M(a,b)=(a+b,b), N=Z³ with frame swapping its first two standard vectors, and ambient A=[[1,2],[0,1],[3,-1]]. Its coordinate matrix is[[0,1],[1,3],[3,2]]. For id_ℚ in source basis 1 and target basis 2, require [1/2] with coordinate determinant and trace 1/2 but intrinsic determinant and trace 1.

**Single-request working case to implement:** `tests/public_contracts/test_056_coord_v0.py::test_working_constructor`. Request the finite coordinate object for the supplied rank2/rank3 frames and A=[[1,2],[0,1],[3,−1]]. Retain its actual rectangular matrix [[0,1],[1,3],[3,2]] and apply it to(1,1), obtaining(1,4,5). Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_056_coord_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [054-based-module T001](../054-based-module/tasks.md), [055-coord-indexed T001](../055-coord-indexed/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.coord@0`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native Sage matrix/MatrixSpace over selected R, actual rectangular shape and basis comparison. Matrix composition uses matched intermediate frames, and inversion uses the swapped endpoints. Rank is the intrinsic image-module rank on its declared domain. det/trace of a square coordinate matrix are matrix operations; intrinsic scalar det/trace belong to the appropriate endomorphism domain; computing them by a coordinate matrix requires a common frame or actual transport to it (locally with descent if needed). Independent source and target changes yield B_N⁻¹AB_M, not conjugation. Equal-rank finite locally free maps induce actual determinant-line maps, not canonical scalars. Reuse IndexedCoord@0; FLINT/Symplex exact matrices are plausible numeric kernels but do not remove the need for chosen frames and endpoints.
  **After:** cas-dsl T172 and formal constructor/input child [T141](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_056_coord_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_056_coord_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: The fibre Coord(R,Fin(n)) is the actual finite specialization of IndexedCoord. For selected frames of ranks m,n on source M and target N, the actual linear Hom module Hom_R(M,N) is linearly isomorphic to the matrix module Mat_{n×m}(R) (n target rows, m source columns); its underlying-set comparison gives matrix points; at fixed rank these are morphisms of the Coord fibre.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T001](../025-modules-r/tasks.md), [025-modules-r T002](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [055-coord-indexed T002](../055-coord-indexed/tasks.md), [056-coord T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** On coordinate(1,1), frame→A→inverse target frame gives(1,4,5). Reconstruct A exactly and compare both directions. Compose through a changed intermediate frame using the actual frame comparison; omitting it must fail. Apply both selected frame maps and inverse comparisons to id_ℚ; check B_N⁻¹AB_M under independent changes, and conjugation only after using the common frame. Check actual determinant-line map via the top exterior power and its selected trivializations.

**Single-request working case to implement:** `tests/public_contracts/test_056_coord_v0.py::test_working_action`. Request the actual coordinate→abstract-map comparison on that matrix. Retain the reconstructed map and evaluate it on(2,1) in the underlying source, obtaining(4,1,5); the original target frame inverse returns(1,4,5). Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_056_coord_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.coord@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T142](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/056-coord/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_056_coord_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_056_coord_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [056-coord T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Include zero-row/zero-column matrices, identity and a nonidentity invertible shear with inverse. Retain all full-coordinate observations; determinant/trace are used only on their declared endomorphism domain, not on a rectangular map. Apply both selected frame maps and inverse comparisons to id_ℚ; check B_N⁻¹AB_M under independent changes, and conjugation only after using the common frame. Check actual determinant-line map via the top exterior power and its selected trivializations.

**Mandatory release identity control:** implement `tests/public_contracts/test_056_coord_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_056_coord_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_056_coord_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the finite coordinate object for the supplied rank2/rank3 frames and A=[[1,2],[0,1],[3,−1]]. Retain its actual rectangular matrix [[0,1],[1,3],[3,2]] and apply it to(1,1), obtaining(1,4,5). It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_056_coord_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.coord@0`.
  **After:** T001, T002, the exact formal law/release child
  [T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T102.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T102 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
