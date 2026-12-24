# Tasks: Subobjects Groups category implementation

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

**Domain:** **Formal interface required:** Groups and Arrows(Groups); the registered subobject category in `Algebra/Subgroups.lean`, actual subgroup inclusion and ambient group, `fun.subobjects_groups.domain` and `fun.subobjects_groups.inclusion`. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T068](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.subobjects_groups@0`. **Formal implementer:** [009-algebraic-category-catalogue T120/T121/T122](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T120](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T121](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T122](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a07). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SubobjectsGroups.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use actual subgroup inclusions and GAP finite coset/action routines. Left and right coset projections have different invariance equations; a nonnormal subgroup has no group-quotient port.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For G∈Ob(Groups), X∈Ob(Sets), action homomorphism ρ:G⟶_Groups Sym(X) (the group Equiv.Perm X) and x:1⟶X, stabilizer is the subgroup object ({g∈G:ρ(g)(x)=x}↪G), with its actual ambient.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md), [013-groups T001](../013-groups/tasks.md), [013-groups T002](../013-groups/tasks.md), [039-arrows-groups T001](../039-arrows-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Let G=S3 and H=<s=(12)>. H has order2 and is not normal. For r=(123), the maps g↦g(3) and g↦g^-1(3) distinguish the left- and right-coset projections: at r they give1 and2 respectively.

**Single-request working case to implement:** `tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_constructor`. Request the left-coset object G/H for G=S3,H=⟨(12)⟩ once. Evaluate its retained projection at r=(123), requiring the coset corresponding to r(3)=1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.subobjects_groups@0`, including `obj.subgroups.subgroup`, `obj.subgroups.alternating`, `obj.subgroups.kernel`, `obj.subgroups.center`, `obj.subgroups.action_stabilizer`, `meth.inclusion`, `prop.is_abelian`, `prop.is_commutative`, `prop.is_finite`, `meth.cardinality`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use GAP AlternatingGroup(n), Kernel, Subgroup, IsSubgroup, Size, IsAbelian and actual inclusion from native subgroup generators; compare in the selected ambient, retain actual group hom. The cardinality functor uses this subgroup's carrier.
  **After:** cas-dsl T172 and formal constructor/input child [T120](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For G∈Ob(Groups) and H:Subgroup G, the mono-arrow (H↪G)∈Ob(Subobjects(Groups)). Alternating(n)=(Alt(Fin n)↪Sym(Fin n)), kernel(f)=(ker f↪G), center(G)=(Z(G)↪G) for f:G⟶H, are the actual subgroup objects.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [013-groups T002](../013-groups/tasks.md), [039-arrows-groups T002](../039-arrows-groups/tasks.md), [040-subobjects-groups T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** The double-coset classes are H of size2 and HrH of size4. The G-action on G/H has stabilizer H at its identity coset. The function g↦g(3) descends through gH; g↦g(1) does not, since right multiplication by s changes it.

**Single-request working case to implement:** `tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_action`. Request the descent of g↦g(3) through that prepared left-coset projection once. Evaluate the returned factor at the projected r and require1; the separate right-coset and double-coset cases remain full milestones. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.subobjects_groups@0`, including `fun.subobjects_groups.domain`, `fun.subobjects_groups.inclusion`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T121](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/040-subobjects-groups/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [040-subobjects-groups T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Require the actual coset objects, both descents, nontrivial stabilizer and maps. Reject a group quotient by H and a noninvariant factor; neither cardinality nor a representative list without the projection passes.

**Mandatory release identity control:** implement `tests/public_contracts/test_040_subobjects_groups_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_040_subobjects_groups_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the left-coset object G/H for G=S3,H=⟨(12)⟩ once. Evaluate its retained projection at r=(123), requiring the coset corresponding to r(3)=1. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.subobjects_groups@0`.
  **After:** T001, T002, the exact formal law/release child
  [T122](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T068.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T068 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** The #8 selected subgroup operations and action data for finite discriminant groups and the admitted integral matrix groups. The isotropic subgroup locus, actual orbit/stabilizer and selected coset comparisons arise from the stated gluing/cusp sources. No Sylow or composition-series census is an initial requirement. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T108](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.subobjects_groups@1`. **Formal implementer:** [009-algebraic-category-catalogue T123/T124/T125](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T123](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T124](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T125](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#040-subobjects-groups-a11). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.SubobjectsGroups.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the source-prescribed finite subgroup/action algorithms or selected arithmetic matrix-group implementations, retaining actual ambient embeddings and bilinear/quadratic predicates.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the admitted finite discriminant or supported integral group action, compute the actual stabilizer, transporter and selected conjugate inclusion; preserve the chosen ambient group and map.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md), [013-groups T004](../013-groups/tasks.md), [013-groups T005](../013-groups/tasks.md), [039-arrows-groups T004](../039-arrows-groups/tasks.md), [040-subobjects-groups T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** In the discriminant group of U(2), compare the order-two subgroups generated by e/2 and f/2. They have equal orders but distinct actual inclusions and selected quadratic values; an ambient interchange provides an explicit comparison only when supplied.

**Single-request working case to implement:** `tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_constructor`. Construct the selected subgroup H=⟨[e/2]⟩ in the actual discriminant group of U(2) once. Its returned inclusion sends the nonzero generator to[e/2], not[f/2]. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.subobjects_groups@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use GAP Subgroup, Intersection, Normalizer, Centralizer, Stabilizer, Orbit, Orbits, RepresentativeAction, RightCosets/DoubleCosets on the admitted finite action groups; use actual group maps Image/PreImage and retain chosen representative and inclusion. For finite discriminant subgroup loci combine the native finite subgroup enumeration with the actual bilinear/quadratic predicate.
  **After:** cas-dsl T172 and formal constructor/input child [T123](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the admitted research group map, take subgroup image and preimage with actual restriction and inclusion maps. Index is the cardinal of the coset set; quotient group requires normality.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [013-groups T005](../013-groups/tasks.md), [039-arrows-groups T005](../039-arrows-groups/tasks.md), [040-subobjects-groups T002](tasks.md), [040-subobjects-groups T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Compute stabilizer/orbit maps for the selected finite action and verify the stabilizer equation on each generator. Retain the actual representative-action homomorphism and its inverse where required, rather than only the orbit count.

**Single-request working case to implement:** `tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_action`. Request the orbit map of H under the prepared order-two ambient isometry interchanging e and f once. Apply the returned map to the nonidentity isometry and require the actual subgroup⟨[f/2]⟩ with its inclusion. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.subobjects_groups@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T124](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/040-subobjects-groups/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_040_subobjects_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_040_subobjects_groups_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [040-subobjects-groups T003](tasks.md), [040-subobjects-groups T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Keep the full Dawes/Sterk, gluing/cusp and admitted integral matrix-group source scope and native algorithm hypotheses. Do not replace those groups with an arbitrary finite group having the same invariants.

**Mandatory release identity control:** implement `tests/public_contracts/test_040_subobjects_groups_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_040_subobjects_groups_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the selected subgroup H=⟨[e/2]⟩ in the actual discriminant group of U(2) once. Its returned inclusion sends the nonzero generator to[e/2], not[f/2]. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_040_subobjects_groups_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.subobjects_groups@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T125](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T108.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T108 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
