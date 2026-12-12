# Tasks: Bil Wform category implementation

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

**Domain:** Actual variable-value bilinear forms over Q and Z on the selected finite-dimensional/free modules; retain carrier and selected value module (which need not be the scalar ring), form map and actual form-preserving morphisms. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T039](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.bil_wform@0`. **Formal implementer:** [003-arithmetic-lattice-foundations T060/T061/T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For commutative R, M,W∈Ob(Mod_R), b∈B_R(M,M;W)=M→ₗ[R]M→ₗ[R]W (the actual bilinear-map set), formed(R,M,W,b)∈Ob(BilWForm(R)) with pairing induced by the tensor-product lift. Carrier:BilWForm(R)⥤Mod_R on actual formed objects and arrows.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.bil_wform@0`, including `obj.bil_wform.formed`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the existing native Sage form and matrix pairing computation (sage_bilinear_lift.py); pairing with values W is the actual linear map from the tensor, represented by component matrices only in a selected basis. Formed map (f,α) retains both components and compares αb with b'(f⊗f) on the generating pairs. Native matrix operations and tensor comparison from Modules, not a second form algebra.
  **After:** cas-dsl T172 and formal constructor/input child [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For commutative R, M,W∈Ob(Mod_R), b∈B_R(M,M;W)=M→ₗ[R]M→ₗ[R]W (the actual bilinear-map set), formed(R,M,W,b)∈Ob(BilWForm(R)) with pairing induced by the tensor-product lift. Carrier:BilWForm(R)⥤Mod_R on actual formed objects and arrows.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.bil_wform@0`, including `fun.bil_wform.carrier`, `mor.bil_wform.from_module_maps`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/031-bil-wform/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

- [ ] T003 Publish and integrate the complete `cat.bil_wform@0`.
  **After:** T001, T002, the exact formal law/release child
  [T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T039.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T039 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Extend to the admitted integral root-lattice forms, metric dual and discriminant, actual to_dual and to_discriminant maps, and cokernel with its projection and mediating map. Use obj.bil_wform.metric_dual/discriminant/cokernel, mor.bil_wform.to_metric_dual/to_discriminant/cokernel_projection/cokernel_desc and the declared cokernel port. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T074](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.bil_wform@1`. **Formal implementer:** [003-arithmetic-lattice-foundations T063/T064/T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
Its separate constructor/input task is [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
map/action task is [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and full-law release task is
[T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For L=(M,W,b), α:W⟶_Mod_R W', changedValues(L,α)=(M,W',α∘b)∈Ob(BilWForm(R)) and defining arrow (id_M,α):L⟶changedValues(L,α). For q:R⟶_CommRing S, baseChange(q):BilWForm(R)⥤BilWForm(S) with actual tensor-extended modules and pairing, and its actual map action.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.bil_wform@1`, including `obj.bil_wform.changed_values`, `obj.bil_wform.extended_scalars`, `obj.bil_wform.integral_form`, `obj.bil_wform.root_lattice_a`, `obj.bil_wform.root_lattice_a_dual`, `obj.bil_wform.root_lattice_a_discriminant`, `obj.bil_wform.metric_dual`, `obj.bil_wform.discriminant`, `obj.bil_wform.cokernel`, `colim.bil_w_form.cokernel`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** For integral nondegenerate form use native Gram matrix, rational inverse/dual, Sage IntegralLattice.dual_lattice() and discriminant_group(), and actual Smith quotient projection; backends/sage_discriminant.py at 7663031 computes only order/descriptor: its cokernel invokes smith_order and emits named apex/projection, and its cardinality recomputes order from the root parameter.
  **After:** cas-dsl T172 and formal constructor/input child [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For L=(M,W,b), α:W⟶_Mod_R W', changedValues(L,α)=(M,W',α∘b)∈Ob(BilWForm(R)) and defining arrow (id_M,α):L⟶changedValues(L,α). For q:R⟶_CommRing S, baseChange(q):BilWForm(R)⥤BilWForm(S) with actual tensor-extended modules and pairing, and its actual map action.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.bil_wform@1`, including `mor.bil_wform.to_changed_values`, `fun.bil_wform.base_change`, `mor.bil_wform.root_lattice_a_to_dual`, `mor.bil_wform.root_lattice_a_to_discriminant`, `mor.bil_wform.to_metric_dual`, `mor.bil_wform.to_discriminant`, `mor.bil_wform.cokernel_projection`, `mor.bil_wform.cokernel_desc`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/031-bil-wform/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

- [ ] T006 Publish and integrate the complete `cat.bil_wform@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T074.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T074 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
