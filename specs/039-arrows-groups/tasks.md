# Tasks: Arrows Groups category implementation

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

**Domain:** **Formal interface required:** Groups; the registered category of arrows of groups in `Algebra/Subgroups.lean`, actual homomorphism endpoints and commutative squares, `fun.arrows_groups.kernel` and `meth.group_arrow_kernel`. Return the actual subgroup and its inclusion, and the induced kernel map on a square, with its compatibility data. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T067](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.arrows_groups@0`. **Formal implementer:** [009-algebraic-category-catalogue T114/T115/T116](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T114](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T115](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T116](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ArrowsGroups.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use GAP's actual GroupHomomorphismByImages, source/range, Kernel and induced generator maps. A square is admitted by its full homomorphism and commutation conditions; a scalar kernel size is not a subgroup.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For f:G⟶_Groups H, Arrow.mk f∈Ob(Arr(Groups)). For selected arrows f,g, (a,b) is the morphism of arrows satisfying g∘a=b∘f.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Take sign:S3→C2 with r=(123)↦0 and s=(12)↦1. Its kernel is A3 with actual inclusion; check r lies in it and s does not.

**Single-request working case to implement:** `tests/public_contracts/test_039_arrows_groups_v0.py::test_working_constructor`. Request the kernel of sign:S3→C2 once. Its returned inclusion admits r=(123) and sends it to the actual r in S3. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [013-groups T002](../013-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.arrows_groups@0`, including `meth.group_arrow_kernel`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse gap_groups.py with GAP GroupHomomorphismByImages, Kernel, Source, Range, Image and IsInjective/IsSurjective. Keep the actual kernel subgroup, its inclusion into source, and induced square from the actual group maps. A sign hom is not replaced by a scalar count. GAP ch.40 documents maps and their preimages.
  **After:** cas-dsl T172 and formal constructor/input child [T114](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Kernel:Arr(Groups)⥤Subobjects(Groups), f↦(ker f↪G), actual induced subgroup square on maps; Codomain:Arr(Groups)⥤Groups sends f:G⟶H to H and a square (a,b) to b.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [013-groups T002](../013-groups/tasks.md), [039-arrows-groups T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Conjugation by s on S3 and identity on C2 form a commuting square. Its kernel action sends r↦r^-1, a nonidentity automorphism of A3. Check inclusion compatibility, both square compositions and the identity action.

**Single-request working case to implement:** `tests/public_contracts/test_039_arrows_groups_v0.py::test_working_action`. Apply the kernel functor to the prepared square(conjugation by s=(12),id_C2) once. The returned kernel map sends r↦r⁻¹, which differs from r. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.arrows_groups@0`, including `fun.arrows_groups.kernel`, `fun.arrows_groups.codomain`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T115](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/039-arrows-groups/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [039-arrows-groups T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete the original group-arrow/kernel programme on its admitted presentations; returned subgroup maps must remain callable in later requests and preserve actual endpoints.

**Mandatory release identity control:** implement `tests/public_contracts/test_039_arrows_groups_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_039_arrows_groups_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_039_arrows_groups_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the kernel of sign:S3→C2 once. Its returned inclusion admits r=(123) and sends it to the actual r in S3. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.arrows_groups@0`.
  **After:** T001, T002, the exact formal law/release child
  [T116](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T067.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T067 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** The homomorphisms induced on finite discriminant modules and supported integral matrix-group actions in #8. Supply kernel/image, normal quotient comparison and specified preimage operations; arbitrary infinite group homomorphism search is not admitted. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T124](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.arrows_groups@1`. **Formal implementer:** [009-algebraic-category-catalogue T117/T118/T119](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T117](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T118](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T119](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#039-arrows-groups-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ArrowsGroups.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use native exact image/kernel/normal quotient/preimage algorithms on the specified finite or admitted integral group maps. Preserve actual generators, induced homomorphisms and source-specific infinite-group hypotheses.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the selected map to a finite discriminant action group, decide and lift a point of its image when required by the prescribed lift procedure; retain the actual preimage fibre and kernel.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [013-groups T004](../013-groups/tasks.md), [013-groups T005](../013-groups/tasks.md), [039-arrows-groups T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For q:C4→C2,1↦1, kernel={0,2} and the fibre of1 is{1,3}. The actual comparison C4/ker(q)→C2 sends class1 to1 and has its supplied inverse.

**Single-request working case to implement:** `tests/public_contracts/test_039_arrows_groups_v1.py::test_working_constructor`. Request the kernel of q:C4→C2,1↦1, once. Its returned inclusion sends its nonzero point to2 in C4. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.arrows_groups@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** GAP Image, Kernel, NaturalHomomorphismByNormalSubgroup, PreImagesRepresentative on the actual supported group map; induced comparison G/ker→im from generator images and its inverse via actual lifts. On integral infinite groups use the existing selected Sage Extensions group-action map and its finite image or admitted algorithms; GAP general kernel requires a suitable presentation/word decomposition (ch.40.3).
  **After:** cas-dsl T172 and formal constructor/input child [T117](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the admitted research group homomorphism compute kernel and image inclusions, normal quotient G/ker f, and its actual comparison to im f, preserving induced square maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [013-groups T005](../013-groups/tasks.md), [039-arrows-groups T002](tasks.md), [039-arrows-groups T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Use the square on q induced by negation on C4 and identity on C2: kernel action fixes2 while the original source map exchanges1,3. Verify image, quotient and preimage equations with these actual maps.

**Single-request working case to implement:** `tests/public_contracts/test_039_arrows_groups_v1.py::test_working_action`. Apply the kernel functor to the prepared square(negation_C4,id_C2) on q once. Its returned map fixes the actual nonzero kernel point2; the original source map remains negation. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.arrows_groups@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T118](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/039-arrows-groups/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_039_arrows_groups_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_039_arrows_groups_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [039-arrows-groups T003](tasks.md), [039-arrows-groups T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain all selected discriminant and integral matrix-group action consumers; finite image data do not authorize a general infinite homomorphism search or replace its source-specific kernel algorithm.

**Mandatory release identity control:** implement `tests/public_contracts/test_039_arrows_groups_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_039_arrows_groups_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_039_arrows_groups_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the kernel of q:C4→C2,1↦1, once. Its returned inclusion sends its nonzero point to2 in C4. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/gap_groups.py tests/public_contracts/test_039_arrows_groups_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.arrows_groups@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T119](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T124.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T124 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
