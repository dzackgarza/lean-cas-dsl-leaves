# Tasks: Subobjects Sets category implementation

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

**Domain:** A finite explicit subset of a selected ambient in Sets@0/1 is an actual monomorphism with its domain, ambient and point inclusion. Use Foundation/Subsets, fun.sets.whole_subset and fun.subobjects_sets.domain. Co-develop the finite Core(Subobjects(Sets)) and point/subset predicate interfaces. Preserve the selected ambient for membership and extensional subset equality; compare extents in that ambient. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T013](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.subobjects_sets@0`. **Formal implementer:** [005-catalogue-foundation-and-release T036/T037/T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T036](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T037](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a04), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SubobjectsSets.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Represent a subobject by its actual selected mono, native finite map and ambient image. Image/corestriction and pullback mediators use the selected finite construction interface. Equality of images in one ambient does not erase the selected domain or comparison maps.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For X,E∈Ob(Sets), mono i:E↪X, S=(i:E⟶X,Mono i)∈Ob(Subobjects(Sets)), the actual full subcategory of Arrow(Sets) on monos. Its domain is E, ambient X, and inclusion i:E⟶X. Domain:Subobjects(Sets)⥤Sets.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T024](../001-sets/tasks.md), [001-sets T027](../001-sets/tasks.md), [006-subobjects-sets T012](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Let X={a,b,c}, E={u,v},i(u)=a,i(v)=c. Obtain this actual mono, its image{a,c}, its domain and its inclusion. A relabelled E′={r,s} with the same image is a different selected mono with a public comparison. Reject j:{u,v}→X constant a as a mono.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_constructor`. Admit selected mono i:{u,v}→{a,b,c}, u↦a,v↦c. Apply returned inclusion at v:c, with actual domain{u,v} and image{a,c}. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.subobjects_sets@0`, including `meth.contains`, `meth.set_eq`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse Sage Set on decoded values, native intersection/union and the inclusion map from actual extent to ambient; equality/containment compare images in that ambient. No duplicate CAS hierarchy for mono arrows. Reuse Sage FiniteSetMaps for graph application with its actual endpoints, the selected image factorization and native pullback construction in Sets research.
  **Additional exact prerequisite:** local T012 and native001 T024's complete public releases.
  **After:** cas-dsl T172 and formal constructor/input child [T036](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For X,E∈Ob(Sets), mono i:E↪X, S=(i:E⟶X,Mono i)∈Ob(Subobjects(Sets)), the actual full subcategory of Arrow(Sets) on monos. Its domain is E, ambient X, and inclusion i:E⟶X. Domain:Subobjects(Sets)⥤Sets.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [006-subobjects-sets T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For f:X→Y={0,1}, f(a)=f(b)=0,f(c)=1 and A={a},B={0}, compute f[A]={0} and f⁻¹[B]={a,b}. Invoke the adjunction bijection on actual containment triangles, both inverse transposes, unit/counit, triangle equations and naturality along a nonidentity ambient map. A factor into E exists for a map with image{a,c}; a map hittingb rejects. A square with wrong ambient composite rejects.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_action`. Pull back{0} along f(a)=f(b)=0,f(c)=1. Returned preimage{a,b}; apply its inclusion at b then f, and compare returned restriction: both0. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.subobjects_sets@0`, including `fun.subobjects_sets.domain`, `fun.subsets.contains`, `fun.subsets.set_eq`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T037](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/006-subobjects-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [006-subobjects-sets T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain the full selected-MonoOver image/pullback adjunction and all endpoint/comparison maps, including noninjective/nonsurjective f and empty subobjects. A Boolean subset answer alone cannot close a morphism or adjunction check.

**Mandatory release identity control:** implement `tests/public_contracts/test_006_subobjects_sets_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_006_subobjects_sets_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Admit selected mono i:{u,v}→{a,b,c}, u↦a,v↦c. Apply returned inclusion at v:c, with actual domain{u,v} and image{a,c}. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.subobjects_sets@0`.
  **After:** T001, T002, the exact formal law/release child
  [T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T013.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T013 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Extend to named finite and countable ambient objects of Sets@2, explicitly finite subobjects, the extension of the same selected pullback/image/direct-image maps to admitted named domains and TwoSubsets. Preserve actual inclusions and the full selected image maps, not only cardinality. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T069](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.subobjects_sets@1`. **Formal implementer:** [005-catalogue-foundation-and-release T039/T040/T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T039](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T040](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SubobjectsSets.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use actual finite source extents and maps into named finite/countable parents, native image and preimage filtering over the admitted finite domains, with the selected inclusion/square retained. No finite-target restriction is inferred.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same actual mono-arrow objects, squares, domain/inclusion actions and predicates to named ambient sets and finite image/pullback subobjects; image transport uses the supplied map.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md), [006-subobjects-sets T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Use the mono of{-2,0,3} into ZZ and the finite map n↦2n into ZZ. Its direct image is{-4,0,6}; retain the source and image inclusions. Build a second relabelled domain with that same image and its actual comparison.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_constructor`. Construct mono{-2,0,3}↪ZZ and its direct image under doubling. Apply returned image inclusion at6:6 in ZZ; image{-4,0,6}. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.subobjects_sets@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native finite maps, Set membership, direct image by application and inverse-image filtering on the actual finite domains; retain the square and restriction map.
  **After:** cas-dsl T172 and formal constructor/input child [T039](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the same actual mono-arrow objects, squares, domain/inclusion actions and predicates to named ambient sets and finite image/pullback subobjects; image transport uses the supplied map.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [006-subobjects-sets T002](tasks.md), [006-subobjects-sets T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Pull back the selected finite target subset{0,6,9} along that finite-source map; the source result is{0,3}. Invoke the restriction/factor maps and check the inclusion square at every actual source point. Reject a supplied square differing only at-2 and compare TwoSubsets/direct-image action on the actual extent.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_action`. Pull back{0,6,9} along that finite-source doubling map. Result{0,3}; apply returned restriction at3 then target inclusion:6 then6. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.subobjects_sets@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T040](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/006-subobjects-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [006-subobjects-sets T003](tasks.md), [006-subobjects-sets T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete all declared named ambient and finite image/preimage continuations; the native algorithm visits the entire supplied finite extent and never enumerates the infinite ambient.

**Mandatory release identity control:** implement `tests/public_contracts/test_006_subobjects_sets_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_006_subobjects_sets_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct mono{-2,0,3}↪ZZ and its direct image under doubling. Apply returned image inclusion at6:6 in ZZ; image{-4,0,6}. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_006_subobjects_sets_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.subobjects_sets@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T069.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T069 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** Extend the actual subobject and predicate interfaces to the explicit symbolic domains of Sets@4/5: bounded integer predicates, progression/image subobjects, root supports, included number systems, and primitive cosets with their selected ambient and membership/equality domains. Compute the declared predicates on these supported forms, without claiming general extensionality decision for arbitrary infinite subsets. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T094](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.subobjects_sets@2`. **Formal implementer:** [005-catalogue-foundation-and-release T042/T043/T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T042](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T043](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#006-subobjects-sets-a08). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SubobjectsSets.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the source-selected exact integer congruence/affine-image specialization, admitted SymPy polynomial/progression predicates and actual Sage polynomial/module subobjects. Preserve the actual ambient and admission hypotheses; equality of rational spans is not equality of integral images.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same predicates to the admitted symbolic subobjects (progressions, images, root supports, selected inclusions, bounded predicates, primitive cosets). Their ambient and inclusion are part of the actual object.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md), [006-subobjects-sets T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Compare images2Z and-2Z through the actual negation map, and distinguish2Z from2Z+1 at0. For f(n)=3n+1, the preimage of2Z is the odd integers; preserve its actual inclusion. Distinguish2Z⊂Z from its rational spanQ under the selected scalar inclusion.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_constructor`. Construct preimage of2Z under n↦3n+1: the odd subobject. Apply returned inclusion at1 and predicate at0:1 and False, since3n+1 is even iff n is odd. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.subobjects_sets@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use selected SymPy symbolic domains in Sets@4 and Sage exact polynomial/module subobjects; the equality of rational spans is not equality of integral images. Actual source predicate and inclusion are retained.
  **After:** cas-dsl T172 and formal constructor/input child [T042](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the same predicates to the admitted symbolic subobjects (progressions, images, root supports, selected inclusions, bounded predicates, primitive cosets). Their ambient and inclusion are part of the actual object.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [006-subobjects-sets T005](tasks.md), [006-subobjects-sets T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Invoke the selected affine image/preimage factors and compare their inclusion composites. A proposed factor of n↦n through2Z rejects, while n↦2n factors. Repeat on a specified polynomial-root fibre and on the derivative primitive coset from the version using their actual public maps, without a generic ImageSet equality oracle.

**Single-request working case to implement:** `tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_action`. Factor h(n)=2n through i:2Z↪ZZ. Apply returned factor at1 then i:actual point2 of2Z, then2 in ZZ; i∘factor=h. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.subobjects_sets@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T043](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/006-subobjects-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_006_subobjects_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_006_subobjects_sets_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [006-subobjects-sets T006](tasks.md), [006-subobjects-sets T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every specified progression, image, bounded predicate, root and primitive-coset domain and its exact rejection boundary. Unsupported symbolic containment is not turned into a Boolean by string simplification.

**Mandatory release identity control:** implement `tests/public_contracts/test_006_subobjects_sets_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_006_subobjects_sets_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct preimage of2Z under n↦3n+1: the odd subobject. Apply returned inclusion at1 and predicate at0:1 and False, since3n+1 is even iff n is odd. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_006_subobjects_sets_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.subobjects_sets@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T094.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T094 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Complete finite mono, arrow and slice interface

This interface is the native prerequisite of [cas-dsl T174](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md). Its
general mathematical definitions remain the actual Sets/Arrow/Over/MonoOver
definitions; the computational restriction is the complete finite domain
specified by that parent's existing public requirements. It is not the full
Subobjects(Sets) adjunction or full slice version. Reuse the initial generic
Arrow APIs and existing finite native routines where they already suffice.
A separate formal implementer supplies [005 T192/T193/T194](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).

### Unit 10: T010

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_finite_mono_slice.py, :(glob)records/timing/**

**Single-request working case to implement:** `tests/public_contracts/test_finite_mono_slice.py::test_working_constructor`. Construct the public selected mono j:J→X once for J={u,v}, X={a,b,c}, j(u)=a,j(v)=c. Its retained underlying arrow applied to v returns c, with exactly J and X as endpoints. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

- [ ] T010 Bind all selected finite mono-arrow, Arrow and Over objects and
  their public domain, ambient and structure-arrow APIs at the exact checked
  interface. An object exposes its actual mathematical arrow, including
  independently constructed objects; no creation receipt, saved initializer
  or ancestry supplies that arrow. **After:** cas-dsl T172 and formal005
  T192. **Complete unit case to implement:**
  `tests/public_contracts/test_finite_mono_slice.py::test_objects_and_public_arrows`.
  Construct an actual finite i:E→X, admit it as a mono exactly when the
  supplied total map is injective, and recover the same E,X,i by public APIs.
  Also construct p:X→B in Over(B), including empty carriers and a nonmonic
  p where Over permits it. A noninjective i must not become a mono because
  another carrier has the same cardinality. **Acceptance:** the complete
  admitted object/accessor interface works through real registered primitive
  calls, with no fabricated native port for an upstream derived operation.
  **Commit check:** `just test-commit` selects the single-request working command above; the complete public case remains a mandatory milestone.

**Preserved complete unit check:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_objects_and_public_arrows` runs the complete original public interface at its milestone, including every fixed control and the full declared domain.

### Unit 11: T011

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_finite_mono_slice.py, :(glob)records/timing/**

**Single-request working case to implement:** `tests/public_contracts/test_finite_mono_slice.py::test_working_action`. With J={u,v},X={a,b,c},j(u)=a,j(v)=c and J′={r,s},X′={0,1,2},j′(r)=0,j′(s)=2 prepared, request the actual commuting square with domain u↦r,v↦s and ambient a↦0,b↦1,c↦2 once. Its retained domain component applied to v is s, with the original selected mono endpoints. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_working_action`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

**Actual public input prerequisites:** [006-subobjects-sets T010](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T011 Bind every supplied finite commuting square and fixed-base
  triangle at its actual endpoints, including identity, composition, whole
  subset and domain comparison continuations. **After:** T010 and formal005
  T193. **Complete unit case to implement:**
  `tests/public_contracts/test_finite_mono_slice.py::test_squares_and_triangles`.
  For i:E→X,j:F→Y,a:E→F,b:X→Y admit the square exactly on b∘i=j∘a;
  for p:X→B,q:Y→B admit u:X→Y exactly on q∘u=p. Invoke the returned
  components in later requests, compose two such squares/triangles and check
  those same equations on the composite. Reject a noncommuting supplied
  square or triangle, even when its endpoints and cardinalities fit.
  **Acceptance:** the public projection and whole-subset/domain comparison
  actions use these actual maps and the exact formal laws, throughout the
  admitted finite restriction. **Commit check:** `just test-commit` selects the single-request working command above; the complete public case remains a mandatory milestone.

**Preserved complete unit check:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_squares_and_triangles` runs the complete original public interface at its milestone, including every fixed control and the full declared domain.

### Unit 12: T012

Paths: leaves.json, README.md, specs/006-subobjects-sets/tasks.md, tests/public_contracts/test_finite_mono_slice.py, :(glob)records/timing/**

**Actual native release working case:** `tests/public_contracts/test_finite_mono_slice.py::test_working_constructor`. Construct the public selected mono j:J→X once for J={u,v}, X={a,b,c}, j(u)=a,j(v)=c. Its retained underlying arrow applied to v returns c, with exactly J and X as endpoints. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. Repeat the same registered native request on the actual published tuple after publication; metadata identity alone does not satisfy this check.

**Focused working-step command:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

**Actual public input prerequisites:** [006-subobjects-sets T011](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T012 Publish the complete tested finite mono/Arrow/Over interface.
  **After:** T010/T011 and formal005 T194. **Complete unit case to implement:** `tests/public_contracts/test_finite_mono_slice.py::test_published_interface`.
  A fresh public consumer pins the formal/contract/native tuple and executes
  both object and square/triangle cases, including their stated negatives
  and returned-map continuations. **Acceptance:** every advertised operation
  of this narrow interface passes at its complete declared domain; publish
  that native revision. Cas-dsl T174 then pins it and completes its separate
  protected acceptance. This producer does not wait on T174, and it closes
  neither full Subobjects@0 nor full Slice@0. **Commit check:** `just
  test-commit`. **Milestone push check:** `just test-push` plus the complete
  public interface case. **Consumers:** cas-dsl T174, Sets T022–T024 below,
  and the full receiving versions that actually require this interface.

**Preserved complete unit check:** `just test-file backends/sage_set_limits.py tests/public_contracts/test_finite_mono_slice.py::test_published_interface` runs the complete original public interface at its milestone, including every fixed control and the full declared domain.
