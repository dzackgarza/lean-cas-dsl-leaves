# Tasks: Core Modules R category implementation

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

**Domain:** Actual isomorphisms of the rational finite-dimensional, integer free and selected residue modules of Modules@0. Use fun.modules.rank: Core(Mod_R) -> Cardinals and fun.modules.annihilator: Core(Mod_R) -> Ideals(R) in Modules/Rank and Operations. Rank is the selected cardinal-valued Module.rank, equal to cardinality of a basis index set when the admitted basis/rank hypotheses apply; it is not the free-part carrier cardinality, and rank_ℤ ℤ=1 while |ℤ|=ℵ₀. Matrix rank is its value on the domain of the actual image mono; finite natural dimension is the explicit finite-cardinal observation and is distinct from intrinsic rank and residue-fibre dimension (rank_ℤ(ℤ/2)=0 while dim_{𝔽₂}(ℤ/2⊗ℤ𝔽₂)=1). The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T038](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_modules_r@0`. **Formal implementer:** [009-algebraic-category-catalogue T099/T100/T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T099](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T100](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreModulesR.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Compute invariants from the actual selected native module/presentation while returning declared categorical points and maps; do not replace module-valued results with formatted integers.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For M,N∈Ob(Mod_R), e:M≅N determines M⟶_Core(Mod_R)N with actual forward/inverse linear maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [025-modules-r T021](../025-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For N=Res_Z(ZZ/4), require rank0, cardinal4 and actual annihilator ideal(4)⊆ZZ with its inclusion. For ZZ² require rank2 and annihilator0; for QQ³ require rank3 and annihilator0 at their actual scalar parents. On ZZ² prepare U=[[1,1],[0,1]] and U⁻¹=[[1,-1],[0,1]] as actual inverse linear maps; diag(2,1) is not an integral isomorphism.

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v0.py::test_working_constructor`. Request Ann_Z(N) once for the prepared restricted module N=Res_Z(ZZ/4). Require the actual ideal(4) in ZZ; its retained inclusion sends the admitted ideal point4 to4 in ZZ. The scalar parent remains ZZ, not ZZ/4. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.core_modules_r@0`, including `meth.rank`, `meth.dim`, `meth.annihilator`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage FreeModule.rank(), native cardinality, native finite residue annihilator via actual scalar-map kernel, rank converted to its finite cardinal. For finite linear map comparisons use native coordinate basis comparison; selected automorphism forward/inverse use actual hom and inverse matrices. End composition is actual linear-map composition, not group multiplication of arbitrary maps.
  **After:** cas-dsl T172 and formal constructor/input child [T099](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Rank_R:Core(Mod_R)⥤Disc(Cardinal), M↦⟨Module.rank R M⟩; Ann_R:Core(Mod_R)⥤Disc(Ideal R), M↦⟨Module.annihilator R M⟩. Both map actions take an actual module isomorphism to the equality arrow on the resulting objects. Compare Disc(Ideal R) with the core of the actual ideal inclusion category, and use its inclusion to Ideal(R) for subsequent ideal operations. The annihilator denotes the ideal {r∈R:∀m∈M,r·m=0}, not its index or a generator.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [030-core-modules-r T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For the supplied integral core isomorphism U, rank and annihilator actions are the actual equality arrows at cardinal2 and the zero ideal. End conjugation sends B=diag(2,3) to UBU⁻¹=[[2,1],[0,3]], whose value at(1,2) is(4,6). Retain actual forward/inverse maps, identities and composition; scalar invariants alone do not certify U.

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v0.py::test_working_action`. Request the map of fun.core_modules_r.endomorphisms on the prepared core arrow U:ZZ²≅ZZ² once. Apply the returned monoid map to B=diag(2,3), then apply its returned endomorphism to(1,2). Require UBU⁻¹=[[2,1],[0,3]] and the actual point(4,6) in ZZ². Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.core_modules_r@0`, including `fun.modules.rank`, `fun.modules.annihilator`, `fun.core_modules_r.automorphisms`, `fun.core_modules_r.endomorphisms`, `cell.core_modules_r.automorphisms_units`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T100](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/030-core-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [030-core-modules-r T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete all original rank/cardinality/annihilator and selected invariant outputs with their exact target categories and actual inclusion/quotient continuations.

**Mandatory release identity control:** implement `tests/public_contracts/test_030_core_modules_r_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_030_core_modules_r_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_030_core_modules_r_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request Ann_Z(N) once for the prepared restricted module N=Res_Z(ZZ/4). Require the actual ideal(4) in ZZ; its retained inclusion sends the admitted ideal point4 to4 in ZZ. The scalar parent remains ZZ, not ZZ/4. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.core_modules_r@0`.
  **After:** T001, T002, the exact formal law/release child
  [T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T038.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T038 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Finite integral presentations, including mixed free and torsion modules: intrinsic rank, annihilator, torsion, actual normalized invariant-factor ideals, cardinality, selected intrinsic invariant-factor direct-sum isomorphism with inverse (available on the module independently of native storage), and selected comparison of endomorphisms. Separate matrix Smith/Hermite diagonalizations retain their actual invertible transformations and maps. The polynomial module and derivative kernel use the same invariant functors when admitted. Neither a countable carrier nor a rank determines the annihilator or an isomorphism. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T078](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_modules_r@1`. **Formal implementer:** [009-algebraic-category-catalogue T102/T103/T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T102](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T103](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a10). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreModulesR.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use native Smith/Hermite algorithms with transformation matrices and actual selected quotient maps, preserving the input presentation; Smith is one internal realization for the separately defined intrinsic invariant-factor decomposition and is not a public prerequisite to it. Retain the induced cokernel comparison from P on the codomain with inverse from P⁻¹ and the domain change Q, plus normalized ideal/associate invariant factors rather than host integers.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For every admitted finitely generated module over a PID (in particular finitely presented over ℤ), the formal owner defines the intrinsic invariant-factor decomposition: free rank, nonzero nonunit invariant-factor ideals/associate classes under the stated normalization, selected direct-sum object R^r⊕⊕R/(d_i) and actual isomorphism and inverse, available irrespective of native representation and without a public matrix/Smith prerequisite. Separately, on selected finite presentations Smith diagonalization returns invertible P,Q and diagonal D with P d Q=D, inducing coker(d)≅coker(D) from P on the codomain with inverse from P⁻¹. Decide iso using normalized invariant-factor ideals and rank; equality of invariants is not the selected map. Transport End/Aut by conjugation along actual module isos; evaluate and compose actual endomorphisms and solve homomorphism constraints on selected coordinate presentations; infinite automorphism groups are exact group objects with selected generators/coordinate presentations where supported, not enumerated sets.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T004](../025-modules-r/tasks.md), [025-modules-r T005](../025-modules-r/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [030-core-modules-r T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For the cokernel of matrix[[2,4],[0,6]]:Z²→Z², verify invariant factors2,6 and order12 together with the actual comparison to Z/2⊕Z/6. For M=Z⊕Z/4 require rank1, annihilator0, cardinal aleph0 and torsion submodule Z/4 with its actual inclusion. For ZZ³ require rank3 and zero torsion. The torsion inclusion sends[1]₄ to(0,[1]₄); these mixed-module/torsion controls are required at this complete Version1 constructor milestone.

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v1.py::test_working_constructor`. Request the actual invariant-factor comparison for coker([[2,4],[0,6]]) once. It returns the selected ZZ/2⊕ZZ/6 object and both comparison maps; retain the map on the original first basis class. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.core_modules_r@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage FGP_Module for actual integer quotient presentation and Sage Extensions presentation source for normalized relation maps and actual annihilator, returning the intrinsic invariant-factor decomposition on the module (Smith on chosen presentations may be the internal algorithm). For free rank use the basis-index cardinal, never the carrier cardinality; for torsion quotient use the actual rank/cardinal distinction and state residue-fibre dimension separately. Do not return determinant as a surrogate ideal or module, and do not make a matrix presentation a public input to the intrinsic operation.
  **After:** cas-dsl T172 and formal constructor/input child [T102](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For every admitted finitely generated module over a PID (in particular finitely presented over ℤ), the formal owner defines the intrinsic invariant-factor decomposition: free rank, nonzero nonunit invariant-factor ideals/associate classes under the stated normalization, selected direct-sum object R^r⊕⊕R/(d_i) and actual isomorphism and inverse, available irrespective of native representation and without a public matrix/Smith prerequisite. Separately, on selected finite presentations Smith diagonalization returns invertible P,Q and diagonal D with P d Q=D, inducing coker(d)≅coker(D) from P on the codomain with inverse from P⁻¹. Decide iso using normalized invariant-factor ideals and rank; equality of invariants is not the selected map. Transport End/Aut by conjugation along actual module isos; evaluate and compose actual endomorphisms and solve homomorphism constraints on selected coordinate presentations; infinite automorphism groups are exact group objects with selected generators/coordinate presentations where supported, not enumerated sets.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [030-core-modules-r T002](tasks.md), [030-core-modules-r T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Apply comparison and inverse to images of both original basis vectors, and verify projection kills both relation columns. The diagonal invariants alone do not pass. For M=ZZ⊕ZZ/4 require Fitt_0=0,Fitt_1=(4),Fitt_2=ZZ at the actual ideal parents, retaining generator-to-ideal maps where the API returns them. Check zero module conventions separately. These full Fitting controls remain mandatory here, independently of the single working comparison request.

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v1.py::test_working_action`. Apply the retained comparison to the class of the original second basis vector once and then its returned inverse continuation. Require the original class exactly in the supplied presentation; retain the fixed defining relation columns as the equality criterion. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.core_modules_r@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T103](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/030-core-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [030-core-modules-r T003](tasks.md), [030-core-modules-r T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain the full integral presentation, torsion, saturation and local invariant scope and all named consumers, with exact parent and change-of-presentation checks.

**Mandatory release identity control:** implement `tests/public_contracts/test_030_core_modules_r_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_030_core_modules_r_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_030_core_modules_r_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the actual invariant-factor comparison for coker([[2,4],[0,6]]) once. It returns the selected ZZ/2⊕ZZ/6 object and both comparison maps; retain the map on the original first basis class. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.core_modules_r@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T078.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T078 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** Extend the invariant functors and their actual comparisons to the selected polynomial-coefficient presentations, including Fitting ideal transport, fibre dimension and local freeness of #9. Co-develop the needed selected ideal extension, scalar change and localization/residue maps, not the whole later geometric API. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T121](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.core_modules_r@2`. **Formal implementer:** [009-algebraic-category-catalogue T105/T106/T107](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T105](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T106](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T107](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a12). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CoreModulesR.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the stated exact commutative-algebra algorithms on actual finite presentations; generic rank cannot stand for local freeness or the full Fitting locus.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same Fitting ideal to selected exact polynomial and polynomial-quotient coefficient rings. For a selected scalar map q:R→S in the supported domains, Fitt_i(S⊗_R M)=S·q(Fitt_i(M)), with actual extended ideal inclusion into S and the selected base-changed presentation (arbitrary base change, not just flat maps). Obtain the extended ideal as the image of the tensored inclusion; the tensored inclusion itself need not be monic.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T007](../025-modules-r/tasks.md), [025-modules-r T008](../025-modules-r/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [030-core-modules-r T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For R=Q[x], M=R⊕R/(x), verify Fitt_1(M)=(x), fibre dimension2 at x=0 and1 at x=1, and local freeness on D(x).

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v2.py::test_working_constructor`. Request the fibre of QQ[x]⊕QQ[x]/(x) at x=0 once. Its returned actual QQ-module has two independent displayed generator images. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.core_modules_r@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the existing Sage Extensions fitting_ideal(index) on the selected relation matrix. It handles unit and oversize minors and transports through a retained localization presentation; negative indices are rejected by this routine, so interpret the mathematical Fitt_{−1}=0 via the existing zero ideal.
  **After:** cas-dsl T172 and formal constructor/input child [T105](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the same Fitting ideal to selected exact polynomial and polynomial-quotient coefficient rings. For a selected scalar map q:R→S in the supported domains, Fitt_i(S⊗_R M)=S·q(Fitt_i(M)), with actual extended ideal inclusion into S and the selected base-changed presentation (arbitrary base change, not just flat maps). Obtain the extended ideal as the image of the tensored inclusion; the tensored inclusion itself need not be monic.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [030-core-modules-r T005](tasks.md), [030-core-modules-r T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For I=(x,y) over Q[x,y], retain relation(-y,x) and Fitt_1(I)=(x,y); generic rank1 does not imply freeness at the origin. Evaluate the actual localization/fibre maps.

**Single-request working case to implement:** `tests/public_contracts/test_030_core_modules_r_v2.py::test_working_action`. Apply the actual localization map for I=(x,y)⊆QQ[x,y] at the multiplicative system generated by x once to the generator x. Its returned point is the corresponding unit-times generator in the localization, with its original relation(−y,x) retained. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.core_modules_r@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T106](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/030-core-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_030_core_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_030_core_modules_r_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [030-core-modules-r T006](tasks.md), [030-core-modules-r T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every specified polynomial/affine invariant and stratification continuation, with actual ideals and inclusion maps. Keep unsupported hypotheses separate from a false mathematical answer.

**Mandatory release identity control:** implement `tests/public_contracts/test_030_core_modules_r_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_030_core_modules_r_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_030_core_modules_r_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the fibre of QQ[x]⊕QQ[x]/(x) at x=0 once. Its returned actual QQ-module has two independent displayed generator images. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_030_core_modules_r_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.core_modules_r@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T107](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T121.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T121 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
