# Tasks: Schemes Over Ring category implementation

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

**Domain:** The selected scheme over Spec(R) from an actual R-algebra of the preceding version. Use family.schemes_over_ring and obj.schemes_over.spec_polynomials/spec_mv_polynomials (Algebra/Schemes). Retain the selected map to Spec(R) induced by the actual coefficient map, not just the underlying scheme. These placements are formal unless a declared computation is demanded. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T047](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.schemes_over_ring@0`. **Formal implementer:** [007-scheme-and-stack-geometry T027/T028/T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
Its separate constructor/input task is [T027](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md),
map/action task is [T028](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and full-law release task is
[T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SchemesOverRing.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): the relative affine anti-equivalence with actual contravariant algebra/scheme action, structure arrows, natural unit/counit and coherence, not strict equality of geometric and coordinate models The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** An object retains its actual structure arrow to Spec R, obtained from the selected coefficient hom. A relative arrow must satisfy the actual triangle, not only have the same carrier and base label. Use the selected coordinate algebra and structure maps through the formal anti-equivalence. Native ring homs run opposite the scheme arrow, and the actual comparison and unit/counit components remain available for subsequent uses.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For R∈Ob(CommutativeRings), the relative polynomial and multivariate polynomial schemes are (Spec(R[x])⟶Spec(R)), (Spec(R[x₀,…,xₙ₋₁])⟶Spec(R)), objects of Over(Spec(R)) via Spec.map of the actual coefficient morphisms.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Over Spec Q[t], compare Spec Q[x] with structure maps t↦x and t↦x². Their underlying affine scheme agrees, but the identity ring map does not define a relative arrow between them.

**Single-request working case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_constructor`. Construct Spec(QQ[x]) over Spec(QQ[t]) using t↦x² once. Apply its retained structure-arrow coordinate map at t and require x² in QQ[x]. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [035-algebras T001](../035-algebras/tasks.md), [035-algebras T002](../035-algebras/tasks.md), [036-schemes T001](../036-schemes/tasks.md), [036-schemes T002](../036-schemes/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.schemes_over_ring@0`, including `obj.schemes_over.spec_polynomials`, `obj.schemes_over.spec_mv_polynomials`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use actual Spec of the coefficient hom and relative Over object; Lean formal placement suffices with the native coefficient data from the algebra. No distinct engine for the relative category. Use the selected coordinate algebra and structure maps through the formal anti-equivalence. Native ring homs run opposite the scheme arrow, and the actual comparison and unit/counit components remain available for subsequent uses.
  **After:** cas-dsl T172 and formal constructor/input child [T027](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For R∈Ob(CommutativeRings), the relative polynomial and multivariate polynomial schemes are (Spec(R[x])⟶Spec(R)), (Spec(R[x₀,…,xₙ₋₁])⟶Spec(R)), objects of Over(Spec(R)) via Spec.map of the actual coefficient morphisms.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [035-algebras T002](../035-algebras/tasks.md), [036-schemes T002](../036-schemes/tasks.md), [037-schemes-over-ring T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For the polynomial relative object, use a generator map preserving the given base and verify the triangle on t. Projection to Schemes returns precisely that underlying arrow. Check the unit/counit actual inverse components and naturality for a nonidentity relative arrow using its actual base structure map; run the original base-change and scheme-arrow controls.

**Single-request working case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_action`. Admit the relative endomorphism induced by x↦−x on that prepared object once. Apply its retained coordinate map at x and require−x; its structure triangle still sends t to x². Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.schemes_over_ring@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T028](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/037-schemes-over-ring/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [037-schemes-over-ring T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete the registered relative polynomial/multivariate placements and actual computational continuations without adding an independent relative-scheme engine. Check the unit/counit actual inverse components and naturality for a nonidentity relative arrow using its actual base structure map; run the original base-change and scheme-arrow controls.

**Mandatory release identity control:** implement `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct Spec(QQ[x]) over Spec(QQ[t]) using t↦x² once. Apply its retained structure-arrow coordinate map at t and require x² in QQ[x]. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.schemes_over_ring@0`.
  **After:** T001, T002, the exact formal law/release child
  [T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T047.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T047 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** In the affine subcategory over Spec R, transport the actual algebra structure arrows, not just the selected coordinate algebra or base label. An arrow over Spec R must satisfy its commuting triangle; the carrier identity between distinct structure maps is invalid. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T114](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.schemes_over_ring@1`. **Formal implementer:** [007-scheme-and-stack-geometry T030/T031/T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
Its separate constructor/input task is [T030](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md),
map/action task is [T031](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and full-law release task is
[T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#037-schemes-over-ring-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SchemesOverRing.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): the relative affine anti-equivalence with actual contravariant algebra/scheme action, structure arrows, natural unit/counit and coherence, not strict equality of geometric and coordinate models The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use the actual algebra pushout and contravariant scheme maps for base change. The generic slice postcomposition/pullback adjunction supplies the comparison; retain the selected base morphism and both cartesian legs. Use the selected coordinate algebra and structure maps through the formal anti-equivalence. Native ring homs run opposite the scheme arrow, and the actual comparison and unit/counit components remain available for subsequent uses.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the selected relative affine presentation and base-ring map use the actual base-change object, structure maps and cartesian square; compute section/fibre only on supplied maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [035-algebras T004](../035-algebras/tasks.md), [035-algebras T005](../035-algebras/tasks.md), [036-schemes T004](../036-schemes/tasks.md), [036-schemes T005](../036-schemes/tasks.md), [037-schemes-over-ring T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Base change Q[t]→Q,t↦0 for structures t↦x² and t↦x. Their fibres are respectively Spec Q[x]/(x²) and Spec Q, with the former retaining its nonzero nilpotent class.

**Single-request working case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_constructor`. Request base change of t↦x² along QQ[t]→QQ, t↦0, once. Its retained fibre coordinate ring QQ[x]/(x²) contains a nonzero class[x] with square0. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.schemes_over_ring@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse Sage Extensions relative_spec.py, relative_proj.py, base_change.py, families.py on admitted actual presentations. Compute tensor pushout of coordinate algebras, not a point sample; return actual cartesian square and residue maps from supplied point. Later geometry includes Legendre/A2 Picard–Fuchs and monodromy with actual integral/local-system maps, not merely indicial roots. Use the selected coordinate algebra and structure maps through the formal anti-equivalence. Native ring homs run opposite the scheme arrow, and the actual comparison and unit/counit components remain available for subsequent uses.
  **After:** cas-dsl T172 and formal constructor/input child [T030](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the selected relative affine presentation and base-ring map use the actual base-change object, structure maps and cartesian square; compute section/fibre only on supplied maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [035-algebras T005](../035-algebras/tasks.md), [036-schemes T005](../036-schemes/tasks.md), [037-schemes-over-ring T002](tasks.md), [037-schemes-over-ring T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** On the square-zero fibre, x↦2x is a nonidentity endomorphism. Distinct maps x↦z and x↦-z into a target with z²=0 give distinct compatible mediators. Reject the identity between the two incompatible original structure maps. Check the unit/counit actual inverse components and naturality for a nonidentity relative arrow using its actual base structure map; run the original base-change and scheme-arrow controls.

**Single-request working case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_action`. Admit the relative fibre endomorphism x↦2x once and apply its returned coordinate map to[x], requiring2[x] in the same actual square-zero fibre. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.schemes_over_ring@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T031](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/037-schemes-over-ring/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_037_schemes_over_ring_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [037-schemes-over-ring T003](tasks.md), [037-schemes-over-ring T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain the full relative affine/open/closed/fibre/section and later family/cohomological scope. A supplied residue-field point is used through its actual ring map; no reconstructed reduced fibre or arbitrary section closes this version. Check the unit/counit actual inverse components and naturality for a nonidentity relative arrow using its actual base structure map; run the original base-change and scheme-arrow controls.

**Mandatory release identity control:** implement `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request base change of t↦x² along QQ[t]→QQ, t↦0, once. Its retained fibre coordinate ring QQ[x]/(x²) contains a nonzero class[x] with square0. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_037_schemes_over_ring_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.schemes_over_ring@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T114.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T114 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
