# Tasks: Integral Lattice category implementation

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

**Domain:** The selected A_n integral lattice objects (the existing named A_n construction is registered at BilWForm; expose the corresponding integral-lattice object if needed) and registered E8 integral lattice objects on their selected free integer modules and Gram/form data, including rank, actual form and underlying module maps. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T042](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.integral_lattice@0`. **Formal implementer:** [003-arithmetic-lattice-foundations T084/T085/T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T084](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T085](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.IntegralLattice.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the actual integral lattice parent, bilinear form and selected basis/comparison; positivity, parity and nondegeneracy are checked only where the declared lattice interface requires them.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: E8∈Ob(IntegralLattice(ℤ)) with its actual specified form and carrier; a selected admitted integral lattice is an object of IntegralLattice(R) with the formal lattice structure/evidence. ForgetForm:IntegralLattice(R)⥤BilinModule(R,R), with actual map action.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Construct negative A2 with Gram[[-2,1],[1,-2]] and its selected basis; compare to a relabelled basis by the supplied integral matrix and inverse. Retain the named E8 sign/basis conventions required by the source.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v0.py::test_working_constructor`. Construct the negative A₂ lattice with Gram[[-2,1],[1,−2]] once. Its retained pairing of the two supplied basis points is1, with both diagonal values−2. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.integral_lattice@0`, including `obj.integral_lattice.e8`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage IntegralLattice(G) or named root construction with the specified Gram sign and actual basis; the formal data determine the named Gram, not the engine's default sign. Compute actual module rank and pairing by the native lattice/module methods. Reuse the existing sage_modules.py and sage_discriminant.py relevant native computations, not their hard-coded root-order shortcuts.
  **After:** cas-dsl T172 and formal constructor/input child [T084](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: E8∈Ob(IntegralLattice(ℤ)) with its actual specified form and carrier; a selected admitted integral lattice is an object of IntegralLattice(R) with the formal lattice structure/evidence. ForgetForm:IntegralLattice(R)⥤BilinModule(R,R), with actual map action.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [034-integral-lattice T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For h=-Id on the supplied negative A2 lattice with G=[[-2,1],[1,-2]], verify hᵀGh=G. The actual ForgetForm map keeps the fixed value module ZZ, sends e1 to-e1 and e2 to-e2, and preserves self-pairings-2 and cross-pairing1. Retain the supplied integral basis comparison and its inverse; dual and discriminant continuations belong to Version1.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v0.py::test_working_action`. Request fun.integral_lattice.forget_form.map on the prepared isometry h=-Id of the negative A₂ lattice once. Apply its returned formed-module map to e1 and e2: the actual results are-e1 and-e2 in the forgotten lattice, with pairing1 and both self-pairings-2 in the unchanged value module ZZ. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.integral_lattice@0`, including `fun.integral_lattice.forget_form`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T085](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/034-integral-lattice/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [034-integral-lattice T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Keep every original lattice construction, direct sum, dual, discriminant and isometry workload, including actual maps and sign conventions. Equal determinant/signature is not an isometry.

**Mandatory release identity control:** implement `tests/public_contracts/test_034_integral_lattice_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_034_integral_lattice_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_034_integral_lattice_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the negative A₂ lattice with Gram[[-2,1],[1,−2]] once. Its retained pairing of the two supplied basis points is1, with both diagonal values−2. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.integral_lattice@0`.
  **After:** T001, T002, the exact formal law/release child
  [T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T042.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T042 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** The selected dual/discriminant and quotient continuations through BilWForm@1 and actual formed-module/lattice comparisons. Preserve the supplied form, defining inclusion, ambient and quotient map; compute exact integer elementary divisors and invariants on the actual input. The further finite discriminant and gluing domain is Version 2. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T084](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.integral_lattice@1`. **Formal implementer:** [003-arithmetic-lattice-foundations T087/T088/T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T087](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T088](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.IntegralLattice.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the selected exact lattice algorithms with transformation maps; classifications and search results must supply the actual integral/rational matrices and inverse comparisons required by the API.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Use actual BilWForm(R) metric dual/discriminant objects and their defining formed morphisms from the integral-form object, as specified by BilWForm@1. Extend the selected lattice/form maps and quotient continuations without losing the actual scalar/value/ambient data.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [031-bil-wform T004](../031-bil-wform/tasks.md), [031-bil-wform T005](../031-bil-wform/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md), [032-bilin-module T012](../032-bilin-module/tasks.md), [034-integral-lattice T001](tasks.md), [048-quotients-modules-r T004](../048-quotients-modules-r/tasks.md), [048-quotients-modules-r T005](../048-quotients-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For the negative A2 lattice L with G=[[-2,1],[1,-2]], retain V=QQ², L#=G⁻¹ZZ², its actual inclusion into V and its comparison with Hom_Z(L,ZZ). The point w=G⁻¹e1=(-2/3,-1/3) maps to those exact rational coordinates and pairs with e1,e2 as1,0. The discriminant quotient L#/L has order3 with its actual projection and comparison to coker(G), not just that order.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v1.py::test_working_constructor`. Request the metric dual of the prepared negative A₂ lattice with G=[[-2,1],[1,-2]] once. Its returned inclusion into QQ² sends the admitted point w=G⁻¹e1=(-2/3,-1/3) to those exact coordinates; its returned Hom comparison evaluates w on e1,e2 as1,0. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.integral_lattice@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Native IntegralLattice.dual_lattice(), discriminant_group(), Gram matrices and integer Smith transforms supply the dual and quotient comparison. Retain actual inclusions into rationalization and projection to discriminant group; Sage torsion quadratic module has its own convention (value Q/Z or Q/2Z), so retain the formal comparison instead of confusing b and q.
  **After:** cas-dsl T172 and formal constructor/input child [T087](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the selected arithmetic domain R=ℤ, K=ℚ, V=L⊗K with actual map L↪V. Metric dual L#={x∈V:b_K(x,L)⊆ℤ} with inclusion, and the comparison L#≅Hom_Z(L,ℤ), x↦b_K(x,-). Discriminant A_L=L#/L, with quotient map and actual comparison to coker(adj_b). Discriminant bilinear pairing ([x],[y])↦b_K(x,y) mod ℤ in ℚ/ℤ; for even L, quadratic value b_K(x,x) mod 2ℤ in ℚ/2ℤ (or explicitly compared half-value convention). Return actual value quotient maps and form. Its cardinality is abs det G for a chosen integral basis, as a cardinal object; invariant factors use the actual Smith quotient iso.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [031-bil-wform T005](../031-bil-wform/tasks.md), [032-bilin-module T011](../032-bilin-module/tasks.md), [034-integral-lattice T002](tasks.md), [034-integral-lattice T004](tasks.md), [048-quotients-modules-r T005](../048-quotients-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Use the actual dual inclusion and discriminant projection π:L#→L#/L. The point π(w) has order3 since 3w=(-2,-1) lies in L while w and2w do not. Its bilinear self-value is-2/3 modZZ in the actual ZZ-module QQ/ZZ; its even quadratic value is-2/3 mod2ZZ in QQ/2ZZ, with the declared value quotient maps. Check π kills L and the pairing is unchanged under integral changes of representatives. The value+2/3 modZZ is different and fails this negative-form control.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v1.py::test_working_action`. Apply the actual discriminant bilinear pairing to the prepared class π(w) with itself once, for w=(-2/3,-1/3) in the negative A₂ dual. Require the actual quotient point-2/3 modZZ in the retained ZZ-module QQ/ZZ, with its declared quotient-map comparison; do not substitute+2/3 modZZ. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.integral_lattice@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T088](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/034-integral-lattice/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [034-integral-lattice T003](tasks.md), [034-integral-lattice T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain the full requested enumeration/isometry, discriminant and gluing domains and complete search obligations, not only these small lattices or positive-definite cases.

**Mandatory release identity control:** implement `tests/public_contracts/test_034_integral_lattice_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_034_integral_lattice_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_034_integral_lattice_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the metric dual of the prepared negative A₂ lattice with G=[[-2,1],[1,-2]] once. Its returned inclusion into QQ² sends the admitted point w=G⁻¹e1=(-2/3,-1/3) to those exact coordinates; its returned Hom comparison evaluates w on e1,e2 as1,0. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.integral_lattice@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T084.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T084 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** **Research consumers, after the baseline.** Recover #8, using the original lattice spec and numbered fixtures, not a finite-definite-only surrogate. The stated gluing, isometry, discriminant and submodule operations serve the actual U(3), swap, Dawes complement/glue and Sterk cusp requirements. Retain the 75 invariant-lattice and 128 definite-class requirements with their actual root and glue inclusions. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T115](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.integral_lattice@2`. **Formal implementer:** [003-arithmetic-lattice-foundations T090/T091/T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T090](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T091](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#034-integral-lattice-a10). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.IntegralLattice.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the precise selected primitive isotropic lattice-subobject and reduction conditions. A formed-module quotient with torsion is not silently admitted as an integral lattice.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Orthogonal sum and scaling by nonzero integer on the admitted domain; construct the actual form-preserving inclusions for sum and the changed pairing for scaling (identity of carriers is not in general an isometry). Include standard rank-one and hyperbolic plane objects and A,D,E root lattices with actual root presentations, sign convention and Gram comparison.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [031-bil-wform T012](../031-bil-wform/tasks.md), [032-bilin-module T007](../032-bilin-module/tasks.md), [032-bilin-module T008](../032-bilin-module/tasks.md), [034-integral-lattice T004](tasks.md), [039-arrows-groups T004](../039-arrows-groups/tasks.md), [039-arrows-groups T005](../039-arrows-groups/tasks.md), [040-subobjects-groups T004](../040-subobjects-groups/tasks.md), [040-subobjects-groups T005](../040-subobjects-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For U(2) orthogonal-sum <2>, Ze is primitive isotropic with divisibility2 and yields the stated rank-one reduction; 2Ze is nonprimitive and must fail the lattice reduction admission even though its formed quotient exists. Use U(2) with Gram[[0,2],[2,0]] and subgroup H generated by the discriminant class e/2. The overlattice has basis e/2,f and GramU; original inclusion is diag(2,1). This even-overlattice construction remains a mandatory complete Version2 milestone alongside the reduction case.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v2.py::test_working_constructor`. Request the admitted lattice reduction of U(2)⊥⟨2⟩ along the primitive isotropic submodule ZZe once. Its retained quotient is generated by g with self-pairing2. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.integral_lattice@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage Extensions existing lattice objects, lattice_morphisms.py and lattice_centralizers.py for actual embeddings, isotropic reductions, stabilizer(), discriminant_point_stabilizer/orbit, and restriction maps; use lattices.py is_isometric_to(), discriminant(), orthogonal_group(), stable_orthogonal_group(), stable_positive_orthogonal_group(), overlattice() and the actual orbit constructions.
  **After:** cas-dsl T172 and formal constructor/input child [T090](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For a supplied isometric embedding i:L↪M compute primitivity via torsion-free cokernel, orthogonal complement ker(M→Hom_Z(L,ℤ)), and actual inclusions; compare sum of L and L⊥ to M using the actual embedding and quotient. For a supplied lattice isometry, act on metric dual and discriminant form, including inverse maps; compute the actual induced finite automorphism and kernel of the discriminant representation on the admitted finite definite automorphism groups.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [032-bilin-module T008](../032-bilin-module/tasks.md), [034-integral-lattice T005](tasks.md), [034-integral-lattice T007](tasks.md), [039-arrows-groups T005](../039-arrows-groups/tasks.md), [040-subobjects-groups T005](../040-subobjects-groups/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Apply the actual reduction projection, inclusion and supplied comparison maps to selected generators; retain the negative A2 and U(2) gluing controls and reject a same-invariant map without an actual inverse. For the U(2) even overlattice, its inclusion sends e to(2,0) in the basis e/2,f, preserves pairing and has cokernel H. For Gramdiag(2,2), the class(e+f)/2 is bilinearly isotropic modZZ but has quadratic value1 mod2ZZ; reject it as even-overlattice input. Keep all original nonmaximal-glue and discriminant-comparison controls at this complete Version2 milestone.

**Single-request working case to implement:** `tests/public_contracts/test_034_integral_lattice_v2.py::test_working_action`. Apply that prepared reduction’s projection to g once. Require the retained rank-one generator with self-pairing2; the nonprimitive2ZZe rejection remains a separate full-milestone control. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.integral_lattice@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T091](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/034-integral-lattice/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_034_integral_lattice_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_034_integral_lattice_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [034-integral-lattice T006](tasks.md), [034-integral-lattice T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every original #8 and later lattice workload, including the full75/128 enumerations and indefinite/target-isometry obligations where stated, with actual witnesses and native source-backed completeness.

**Mandatory release identity control:** implement `tests/public_contracts/test_034_integral_lattice_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_034_integral_lattice_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_034_integral_lattice_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the admitted lattice reduction of U(2)⊥⟨2⟩ along the primitive isotropic submodule ZZe once. Its retained quotient is generated by g with self-pairing2. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_discriminant.py tests/public_contracts/test_034_integral_lattice_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.integral_lattice@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T115.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T115 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
