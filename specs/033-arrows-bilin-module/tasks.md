# Tasks: Arrows Bilin Module category implementation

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

**Domain:** Actual arrows between the selected rational formed modules and commutative squares preserving their pairing compatibility. Use the registered arrow constructor and its action along fun.bilin_module.forget and fixed_value. Retain actual carrier maps, fixed value module and endpoints, and the induced square for ordinary-kernel restriction. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T041](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.arrows_bilin_module@0`. **Formal implementer:** [003-arithmetic-lattice-foundations T075/T076/T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T075](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T076](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ArrowsBilinModule.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For f:B⟶_BilinModule(R,W)C, Arrow.mk f is an object of Arr(BilinModule(R,W)); a morphism is the actual square (a,b) with g∘a=b∘f.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.arrows_bilin_module@0`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the selected actual underlying linear map and restriction pairing, module kernel/inclusion, and native coordinate solve for the factor. For a supplied compatible factor return the actual map Y→B′ satisfying both projection equations. Reuse sage_bilinear_lift.py native exact Sage linear-map routines, not its example-specific outputs.
  **After:** cas-dsl T172 and formal constructor/input child [T075](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the selected forget functor U:C⥤D, B∈Ob(C) and mono i:K↪U(B) in D, the declared lift computation yields B'∈Ob(C), j:B'⟶_C B, s:U(B')⟶_D K and t:K⟶_D U(B'), with inverse equations and U(j)=i∘s. For Y∈Ob(C), g:U(Y)⟶K, f:Y⟶B, U(f)=i∘g, return h:Y⟶_C B' satisfying s∘U(h)=g and j∘h=f. Use the actual selected lift.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [033-arrows-bilin-module T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.arrows_bilin_module@0`, including `fun.bilin_module.forget`, `fun.bilin_module.fixed_value`, `lift.bilin_module.restrict`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T076](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/033-arrows-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [033-arrows-bilin-module T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.arrows_bilin_module@0`.
  **After:** T001, T002, the exact formal law/release child
  [T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T041.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T041 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Actual arrow actions for BilinModule@1 change-value/base-change and full composed lifts, with all dependent maps, inverses and compatibility from the previous stage. Use the declared arrow functor actions and the actual selected factorization maps. The full source-comparison and prescribed-stage continuations exercise the same retained maps. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T072](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.arrows_bilin_module@1`. **Formal implementer:** [003-arithmetic-lattice-foundations T078/T079/T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T078](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T079](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a10). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ArrowsBilinModule.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same arrow objects, square and functor actions to full composed lifts and integral carrier/value domains.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md), [033-arrows-bilin-module T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.arrows_bilin_module@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native compositions, selected pullback/restriction and inverse coordinate maps; value change acts on the actual pairing. The selected factorization h2 is obtained by solving the actual defining inclusion after transport of h1, preserving every intermediate source and map. Use the generic lift-composition equations in the spec, not an extra engine algorithm keyed to test IDs.
  **After:** cas-dsl T172 and formal constructor/input child [T078](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Arr(ChangeValue_α):Arr(BilinModule(R,W))⥤Arr(BilinModule(R,W')); Arr(BaseChange_q):Arr(BilinModule(R,W))⥤Arr(BilinModule(S,S⊗_R W)), on actual arrows and commutative squares.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [033-arrows-bilin-module T002](tasks.md), [033-arrows-bilin-module T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.arrows_bilin_module@1`, including `fun.bilin_module.change_value`, `lift.bilin_module.change_value_restriction`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T079](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/033-arrows-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [033-arrows-bilin-module T003](tasks.md), [033-arrows-bilin-module T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.arrows_bilin_module@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T072.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T072 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** The #8 formed restriction, quotient/orthogonal maps and their actual comparison/lift data, including degenerate subobjects used in cusp reductions. In isotropic-quotient-v2.cas, retain the factor of the given relation through the actual orthogonal inclusion, the fixed-value projection and the compatible-map descent. The two selected quotients need not be isomorphic even when their perpendiculars are. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T123](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.arrows_bilin_module@2`. **Formal implementer:** [003-arithmetic-lattice-foundations T081/T082/T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T081](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T082](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#033-arrows-bilin-module-a11). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ArrowsBilinModule.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same actual formed image, underlying kernel restriction and descended quotient maps to the integral formed domains of BilinModule@2, with the original isotropic-reduction and sublattice continuations.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md), [033-arrows-bilin-module T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.arrows_bilin_module@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use existing Sage Extensions formed map/subobject machinery (form_modules.py, lattice_morphisms.py) and Modules@2 quotient descent, retaining the actual relation and resulting pairing. The kernel of a selected underlying linear map and its formed restriction are not an arbitrary categorical kernel of every form category.
  **After:** cas-dsl T172 and formal constructor/input child [T081](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the same actual formed image, underlying kernel restriction and descended quotient maps to the integral formed domains of BilinModule@2, with the original isotropic-reduction and sublattice continuations.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [033-arrows-bilin-module T005](tasks.md), [033-arrows-bilin-module T007](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.arrows_bilin_module@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T082](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/033-arrows-bilin-module/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_033_arrows_bilin_module_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_033_arrows_bilin_module_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [033-arrows-bilin-module T006](tasks.md), [033-arrows-bilin-module T008](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T009 Publish and integrate the complete `cat.arrows_bilin_module@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T123.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T123 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
