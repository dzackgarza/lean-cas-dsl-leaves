# Tasks: Bilin Module category implementation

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

The exact case selectors below are implementation outputs of the assigned
units, run through feature000 T001's existing public focused-selector route
against the actual registered backend. They are ordinary repository tests;
they add no runner or protected mathematical answer source. The native author
chooses admitted inputs independently and checks the public defining equations
and types. The complete linked version remains binding beyond each named
defining-family check. A test file or selector alone is not evidence of a pass.

## Version 0

**Domain:** Selected finite-dimensional rational modules M and W, actual bilinear map M x M -> W and morphisms preserving that fixed W (their images in BilWForm(R) have value map id_W). Execute the independent fixed-value quotient and radical control and reject its one-sided relation before the integral formed quotient consumers. The native lift must work on finite-dimensional rational modules without enumerating their points. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T040](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.bilin_module@0`. **Formal implementer:** [003-arithmetic-lattice-foundations T066/T067/T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T066](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T067](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a09). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BilinModule.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For commutative R and W∈Ob(Mod_R), a fixed-value object B=(M,b)∈Ob(BilinModule(R,W)) with b∈B_R(M,M;W). An arrow f:B⟶C is an R-linear map of carriers preserving b exactly in the fixed W.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.bilin_module@0`, including `obj.bilin_module.bilinear_form`, `obj.bilin_module.restriction`, `obj.bilin_module.ordinary_kernel_restriction`, `obj.bilin_module.rational_diagonal_2_3`, `obj.bilin_module.degenerate_plane`, `obj.bilin_module.degenerate_plane_target`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native Sage exact module/linear map operations to restrict a pairing by the actual kernel/submodule inclusion i:K→M. In coordinates pull back each value component by iᵀB_j i; retain actual i and the value W. Use selected coordinate comparison to factor maps through the restriction.
  **After:** cas-dsl T172 and formal constructor/input child [T066](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For B=(M,b), N an actual Submodule R M, restrict(B,N)∈Ob(BilinModule(R,W)) with pairing b restricted along N↪M. Its defining arrow restrict(B,N)⟶_BilinModule(R,W)B uses the actual module inclusion.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [032-bilin-module T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.bilin_module@0`, including `fun.bilin_module.forget`, `fun.bilin_module.fixed_value`, `cell.bilin_module.carrier_routes`, `mor.bilin_module.restriction_inclusion`, `mor.sets.restricted_form_pairing`, `lift.bilin_module.restrict`, `mor.bilin_module.ordinary_kernel_inclusion`, `mor.bilin_module.degenerate_plane_map`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T067](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/032-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [032-bilin-module T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.bilin_module@0`.
  **After:** T001, T002, the exact formal law/release child
  [T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T040.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T040 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Extend to the full selected change-value/base-change and composed-lift interfaces (fun.bilin_module.change_value/base_change, lift.bilin_module.change_value_restriction and the actual registered lift plans). Retain actual preceding output objects/maps, all dependent scalar/value parameters, comparisons, and nonzero factorization mediators. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T075](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.bilin_module@1`. **Formal implementer:** [003-arithmetic-lattice-foundations T069/T070/T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T069](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T070](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a13). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BilinModule.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The actual paired cone and source comparison have the selected degenerate_plane_with_dot object and both component value maps. For α:W→W′, X with values W, K with values W′ and i:K→changeValue(α)(X), retain the actual comparison changeValue(α)(pulledBack(α,X,i))≅K in both directions, including nonmonic i for the source-comparison construction. This is not the mono-lift admission of an arbitrary i.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md), [032-bilin-module T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.bilin_module@1`, including `obj.bilin_module.degenerate_plane_with_dot`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use actual native module maps and bilinear coefficient maps: postcompose each pairing by α and extend coefficients by q; compose selected restriction and comparison maps. The native solve/coordinate routines factor the supplied compatible map, never replace it by zero. Retain all four outputs of each lift (object, defining arrow, forward and backward) and compose those same maps.
  **After:** cas-dsl T172 and formal constructor/input child [T069](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For α:W⟶_Mod_R W', ChangeValue_α:BilinModule(R,W)⥤BilinModule(R,W') sending b to α∘b and preserving the actual carrier maps; for q:R⟶_CommRing S, BaseChange_q:BilinModule(R,W)⥤BilinModule(S,S⊗_R W) with selected scalar-extension map action.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [032-bilin-module T002](tasks.md), [032-bilin-module T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.bilin_module@1`, including `fun.bilin_module.change_value`, `fun.bilin_module.base_change`, `lift.bilin_module.change_value_restriction`, `mor.bilin_module.degenerate_plane_cone`, `mor.bilin_module.degenerate_plane_paired_cone`, `mor.bilin_module.pulled_back_forward`, `mor.bilin_module.pulled_back_backward`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T070](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/032-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [032-bilin-module T003](tasks.md), [032-bilin-module T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.bilin_module@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T075.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T075 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** The #8 formed-module operations for actual integral submodules, including degenerate restrictions, radicals, orthogonal complements, orthogonal sum, scaling and the fixed-value quotient by the supplied totally isotropic relation on its selected perpendicular, including nonsaturated relations. The radical of the restriction may strictly contain the relation. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T122](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.bilin_module@2`. **Formal implementer:** [003-arithmetic-lattice-foundations T072/T073/T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T072](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T073](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#032-bilin-module-a15). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BilinModule.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the selected scalar/value-change and orthogonal constructions use the actual comparison maps. Do not identify a kernel after nonflat base change with the scalar extension of the old kernel; retain the hypotheses of any comparison.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md), [032-bilin-module T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.bilin_module@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse Sage Extensions form_modules.py and lattice_morphisms.py actual adjoint kernel and quotient operations. The primitive-only isotropic_reduction is not a general formed quotient. The maintained vector isotropic_quotient implementation retains the nonsaturated relation and descends along the actual inclusion with identity value map; it returns the formed object.
  **After:** cas-dsl T172 and formal constructor/input child [T072](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the ordinary adjoint, radical, orthogonal complement, orthogonal sum, scaling and quotient-descent operations of @0 to the admitted integral formed modules. For symmetric B and a selected totally isotropic mono i:S→B, take the actual orthogonal inclusion w:W↪B, j:S→W with wj=i, and the fixed-value quotient q:W→W/im(j), with its actual compatible-map factors. Primitivity is not required for this quotient; torsion is retained.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [032-bilin-module T005](tasks.md), [032-bilin-module T007](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.bilin_module@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T073](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/032-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_032_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_032_bilin_module_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [032-bilin-module T006](tasks.md), [032-bilin-module T008](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T009 Publish and integrate the complete `cat.bilin_module@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T122.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T122 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
