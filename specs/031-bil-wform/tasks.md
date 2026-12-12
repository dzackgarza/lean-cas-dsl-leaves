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


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BilWform.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For commutative R, M,W∈Ob(Mod_R), b∈B_R(M,M;W)=M→ₗ[R]M→ₗ[R]W (the actual bilinear-map set), formed(R,M,W,b)∈Ob(BilWForm(R)) with pairing induced by the tensor-product lift. Carrier:BilWForm(R)⥤Mod_R on actual formed objects and arrows.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [031-bil-wform T012](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [031-bil-wform T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [031-bil-wform T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#031-bil-wform-a10). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BilWform.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_031_bil_wform_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_031_bil_wform_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For L=(M,W,b), α:W⟶_Mod_R W', changedValues(L,α)=(M,W',α∘b)∈Ob(BilWForm(R)) and defining arrow (id_M,α):L⟶changedValues(L,α). For q:R⟶_CommRing S, baseChange(q):BilWForm(R)⥤BilWForm(S) with actual tensor-extended modules and pairing, and its actual map action.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [031-bil-wform T001](tasks.md), [031-bil-wform T012](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [031-bil-wform T002](tasks.md), [031-bil-wform T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [031-bil-wform T003](tasks.md), [031-bil-wform T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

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

## Narrow public interface: selected-bilinear-inputs

**Complete receiving scope:** Basic fixed-value and variable-value formed inputs. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** The actual finite coordinate/value modules and bilinear parameters required by Sets@3 and the initial BilWForm/BilinModule selectors, initially rational modules, including degenerate and zero-dimensional forms. Preserve the selected scalar and value module. No nondegeneracy, lattice dual, discriminant, full cokernel or integral-form programme is a prerequisite.

**Exact mathematical source:** [003-arithmetic-lattice-foundations T102/T103/T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-bilinear-inputs). The public
families include `obj.sets.bilinear_maps`, `mor.sets.bilin_module_pairing`, `mor.sets.formed_pairing`, `mor.sets.formed_form_map`, `mor.sets.formed_quadratic`, `mor.sets.restricted_form_pairing`, `obj.modules.formed_carrier`, `obj.modules.formed_values`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 10: T010

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_bilinear_inputs.py::test_bilinear_input_contract`.

Construct a rational two-dimensional form with matrix diag(1,2), a degenerate form diag(1,0), a zero-dimensional carrier, and an actual vector-valued bilinear map. Evaluate pairing and the returned formMap at actual public vectors and the singleton point; verify quadratic agrees with evaluation on the diagonal. Reject a supplied map failing linearity in either argument. The selected form and value module must remain distinguishable on equal carrier dimensions.

- [ ] T010 Bind the genuine bilinear-map object and its application/admission/evidence, fixed-value (M,b) and variable-value (M,W,b) constructors, and actual carrier/value projections. A formed map has public carrier/value maps (f,α) satisfying α(b(x,y))=b′(f(x),f(y)); fixed-value maps have α=id_W. Read the selected form through its public object API on independently obtained native objects; constructor arguments or a creation recipe cannot supply it.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate), [003-arithmetic-lattice-foundations T102](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 11: T011

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_bilinear_inputs.py::test_formed_evaluation_actions`.

For a selected line inclusion i:Q↪Q², check restricted pairing equals b(i x,i y) and the defining formed inclusion commutes. Exercise a nonidentity compatible pair (f,α), then alter α so the compatibility equation fails and require rejection. Check the fixed-value case uses id_W, the public carrier comparison has both inverse directions, and formMap returns the actual selected bilinear map without recovering hidden initialization.

- [ ] T011 Return pairing_b(x,y)=b(x)(y), formMap_b:1→Bil_R(M,M;W), quadratic_b(x)=b(x)(x), and restriction along the actual selected inclusion i:N↪M by b(i x)(i y). Execute derived diagonal/restriction expressions through their checked public bodies, with no native route descriptors. Check compatibility for actual formed maps, identity/composition, the fixed-value embedding and the genuine carrier comparison component.
  **After:** T010, [003-arithmetic-lattice-foundations T103](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 12: T012

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_bilinear_inputs.py, README.md, specs/031-bil-wform/tasks.md

**Exact semantic case to implement:** `tests/public_contracts/test_selected_bilinear_inputs.py::test_bilinear_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

- [ ] T012 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T011, [003-arithmetic-lattice-foundations T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.
