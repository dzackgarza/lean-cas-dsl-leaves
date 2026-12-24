# Tasks: Core Sets category implementation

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

**Domain:** Explicit finite labeled carriers with supplied mutually inverse maps, including identities and composites. ConstructorRegistration supplies Core(Sets); Foundation/Cardinality supplies fun.sets.cardinality: Core(Sets) -> Cardinals. Use the actual finite native extent and its bijections, producing exact finite cardinal values. Co-develop Sets@0 and Cardinals@0. No isomorphism is synthesized from equal cardinalities. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T005](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_sets@0`. **Formal implementer:** [005-catalogue-foundation-and-release T027/T028/T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T027](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T028](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreSets.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the same native finite maps and whole-domain equality, retaining both supplied maps. Native composition is evaluated at actual labelled endpoints; inverse-pair admission checks both composites. Cardinal equality follows only after that selected isomorphism is admitted.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For X,Y∈Ob(Sets) and an actual isomorphism e:X≅Y, CoreHom.mk(e) : X⟶_Core(Sets)Y. Its forward arrow f:X⟶Y and inverse g:Y⟶X satisfy g∘f=id_X, f∘g=id_Y. For composable selected isomorphisms e:X≅Y and d:Y≅Z, composition retains d∘e and e⁻¹∘d⁻¹; equal endpoints do not identify distinct maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Take X={a,b,c},Y={u,v,w}; supply e(a)=v,e(b)=w,e(c)=u and the explicit inverse. Both equations must hold. Reject a proposed inverse with u↦a and reject an equicardinal target substitution. Include the empty isomorphism.

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v0.py::test_working_constructor`. Admit e:{a,b,c}→{u,v,w}, a↦v,b↦w,c↦u, inverse u↦c,v↦a,w↦b. Apply returned e at b and its inverse at w: w then b. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.core_sets@0`, including `meth.cardinality`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the same Sage Set and FiniteSetMaps values; apply supplied inverse graphs and compare their composites on the whole finite domain. For e:X≅Y and d:Y≅Z, use the native finite-map composition with their actual labeled domain and codomain, constructing d∘e in FiniteSetMaps(X,Z) and e⁻¹∘d⁻¹ in FiniteSetMaps(Z,X) via the corresponding callable compositions.
  **After:** cas-dsl T172 and formal constructor/input child [T027](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For X,Y∈Ob(Sets) and an actual isomorphism e:X≅Y, CoreHom.mk(e) : X⟶_Core(Sets)Y. Its forward arrow f:X⟶Y and inverse g:Y⟶X satisfy g∘f=id_X, f∘g=id_Y. For composable selected isomorphisms e:X≅Y and d:Y≅Z, composition retains d∘e and e⁻¹∘d⁻¹; equal endpoints do not identify distinct maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [002-core-sets T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Compose e with d:Y→{0,1,2}, d(u)=2,d(v)=0,d(w)=1; the forward result is(a↦0,b↦1,c↦2) and the inverse has the specified reverse values. For e′ swapping the e-images ofa,b, check the actual unique left/right comparison e′e⁻¹ and e⁻¹e′ by later invocation, not a stored first map at these endpoints.

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v0.py::test_working_action`. Compose e with d:u↦2,v↦0,w↦1. Apply returned composite at b and inverse at1:1 then b; table a↦0,b↦1,c↦2. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.core_sets@0`, including `mor.core_sets.specified_iso`, `fun.sets.cardinality`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T028](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/002-core-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [002-core-sets T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Check actual identity, inverse and associativity on the supplied maps, whole-map equality and discrete cardinality action. Equal sizes alone never synthesize an isomorphism or select a comparison.

**Mandatory release identity control:** implement `tests/public_contracts/test_002_core_sets_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_002_core_sets_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_002_core_sets_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Admit e:{a,b,c}→{u,v,w}, a↦v,b↦w,c↦u, inverse u↦c,v↦a,w↦b. Apply returned e at b and its inverse at w: w then b. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.core_sets@0`.
  **After:** T001, T002, the exact formal law/release child
  [T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T005.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T005 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Finite objects, selected finite subsets and their direct-image action under actual isomorphisms, including TwoSubsets on arbitrary admitted finite carrier sizes; Foundation/CoreIsomorphisms and TwoSubsets. Retain inverse, composition and the whole induced subset map, including equality of maps on the full selected domain. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T012](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_sets@1`. **Formal implementer:** [005-catalogue-foundation-and-release T030/T031/T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T030](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T031](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a07). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreSets.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use Subsets(X,2), direct image by the supplied map, and the selected GAP permutation-group/label comparison. Conjugation uses the actual forward/inverse bijections and actual permutation action, not group order or native display labels.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Finite Aut : Core(Sets)⥤Groups on selected labeled finite sets (including the empty set, with trivial automorphism group); on a supplied isomorphism e use conjugation a↦e∘a∘e⁻¹, with the actual point comparison to bijections and its inverse. The left Aut(Y) and right Aut(X) actions on Iso(X,Y) use post- and precomposition, with the unique displacements above returned as points of the respective groups by the inverse point comparisons. Co-develop Groups@0 and Core(PointedSets)@0.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md), [002-core-sets T001](tasks.md), [013-groups T001](../013-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** On X={a,b,c}, TwoSubsets(X) consists of{a,b},{a,c},{b,c}. The labelled automorphism group has the actual six bijections. Choose e:X→{u,v,w}, a↦v,b↦w,c↦u, and a transposition t interchanginga,b.

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v1.py::test_working_constructor`. Construct TwoSubsets({a,b,c}); admit actual point{a,c} in the returned extent and use its inclusion. Extent exactly{{a,b},{a,c},{b,c}}; the point retains a,c. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_002_core_sets_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.core_sets@1`, including `meth.two_subsets`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Subsets(S,2), FiniteSetMaps and the actual direct-image map A↦Set(e(x) for x in A). Existing sage_fin_rev.py and sage_power_set.py supply the relevant reversal and cardinal computations. Retain the chosen isomorphism, not merely its cardinal. For finite Aut, reuse the selected GAP permutation groups and generator-image homomorphisms of Groups and the actual label comparisons in pointed-core research.
  **After:** cas-dsl T172 and formal constructor/input child [T030](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: coreRev_n : Fin(n)⟶_Core(Sets)Fin(n) with both arrows Fin.rev; TwoSubsets : Core(Sets)⥤Sets, X↦{A∈𝒫(X):card(A)=2}, e↦direct image along e.forward. The inverse action uses e.inverse.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [002-core-sets T002](tasks.md), [002-core-sets T004](tasks.md), [013-groups T002](../013-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** TwoSubsets(e) sends{a,c} to{v,u}. The conjugate e t e⁻¹ interchangesv,w and fixesu; invoke it at all three target points. Compare composition of two noncommuting permutations with conjugation of their product, and preserve the selected core-map endpoints and both inverse comparisons.

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v1.py::test_working_action`. Apply TwoSubsets to e:a↦v,b↦w,c↦u. Apply returned map at{a,c}, then inverse at the result:{v,u}, then{a,c}. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_002_core_sets_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.core_sets@1`, including `mor.core_sets.fin_rev`, `cmp.sets.fin_reversal`, `fun.core_sets.two_subsets`, `fun.core_sets.automorphisms`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T031](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/002-core-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [002-core-sets T003](tasks.md), [002-core-sets T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete the finite Aut/stabilizer-ambient cell and TwoSubsets continuations, including empty/small carriers where the two-subset object is empty. The actual automorphism action, not only its cardinal or order, is part of publication.

**Mandatory release identity control:** implement `tests/public_contracts/test_002_core_sets_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_002_core_sets_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_002_core_sets_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct TwoSubsets({a,b,c}); admit actual point{a,c} in the returned extent and use its inclusion. Extent exactly{{a,b},{a,c},{b,c}}; the point retains a,c. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_002_core_sets_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.core_sets@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T012.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T012 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** Named countable carriers, polynomial and finite-dimensional vector spaces over the selected countable fields, finite algebraic parents, and actual cardinality actions required by their declared interfaces. Reuse the named presentations of Sets@2/3 and subsequent exact domains when admitted; return countably infinite cardinal only where the mathematical domain warrants it. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T079](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_sets@2`. **Formal implementer:** [005-catalogue-foundation-and-release T033/T034/T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T033](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T034](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#002-core-sets-a09). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreSets.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use declared finite/countable cardinal interpretations for named parents and actual supplied automorphisms. FiniteSetMaps(X) gives End(X) and its composition; supplied finite symmetric-group comparisons identify units. Infinite End is not enumerated.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend card and its equality-arrow action to the selected named countable and finite algebraic objects, including ℚ[x] and ℚⁿ as sets. Their target remains Disc(Cardinal). Use CountableSets@0 for named scalars and finite powers, and CountableSets@1 only when polynomial and actual module carrier observations are supplied; those later carrier domains do not gate the named cardinal action.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T007](../001-sets/tasks.md), [001-sets T027](../001-sets/tasks.md), [002-core-sets T004](tasks.md), [003-cardinals T004](../003-cardinals/tasks.md), [021-commutative-monoids T007](../021-commutative-monoids/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For X={0,1}, End(X) has the two constants, identity and swap, but exactly identity/swap are units. For the named ZZ object admit the explicitly supplied translations n↦n+2 and n↦n-2 as inverses through their public maps; do not enumerate End(ZZ).

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v2.py::test_working_constructor`. Construct End({0,1}); admit swap with swap as inverse in the returned units object. Apply underlying map at0 and inverse at1:1 then0; constants remain nonunits. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.core_sets@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native parent cardinality plus the actual finite/countable formal interpretation; for supplied automorphisms use their actual forward/inverse maps and compose them by the declared conjugation. FiniteSetMaps(X) supplies actual endomaps and composition. A finite symmetric group supplies invertible maps via its chosen label bijection. No enumeration of infinite End.
  **After:** cas-dsl T172 and formal constructor/input child [T033](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend Aut : Core(Sets)⥤Groups to the further admitted domains and implement End : Core(Sets)⥤Monoids. Aut(X) is the group of invertible endomorphisms of X; End(X) is its endomorphism monoid. Along e:X≅Y each map acts by a↦e∘a∘e⁻¹. Retain Aut(X)≅Units(End(X)) in Groups.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T008](../001-sets/tasks.md), [002-core-sets T005](tasks.md), [002-core-sets T007](tasks.md), [003-cardinals T005](../003-cardinals/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** On Fin(2), constant0∘swap is constant0 whereas swap∘constant0 is constant1; preserve composition order. Conjugating the supplied ZZ automorphism n↦-n by n↦n+2 gives n↦4-n. Check the actual evaluated comparison maps and the finite/countable cardinal action.

**Single-request working case to implement:** `tests/public_contracts/test_002_core_sets_v2.py::test_working_action`. Conjugate ZZ reflection by t(n)=n+2, inverse n−2. Apply returned automorphism at1 and inverse at3:3 then1, since t(−t⁻¹(n))=4−n. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.core_sets@2`, including `fun.core_sets.automorphisms`, `fun.core_sets.endomorphisms`, `cell.core_sets.automorphisms_units`, `fun.sets.cardinality`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T034](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/002-core-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_002_core_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_002_core_sets_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [002-core-sets T006](tasks.md), [002-core-sets T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain every named polynomial/vector/countable domain required by the version and the full End/units comparison on its admitted finite domain. No total infinite automorphism search or arbitrary cardinal equality is advertised.

**Mandatory release identity control:** implement `tests/public_contracts/test_002_core_sets_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_002_core_sets_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_002_core_sets_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct End({0,1}); admit swap with swap as inverse in the returned units object. Apply underlying map at0 and inverse at1:1 then0; constants remain nonunits. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_002_core_sets_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.core_sets@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T079.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T079 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
