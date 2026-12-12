# Tasks: Modules R category implementation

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

**Domain:** A finite family a:S→U(M) corresponds by the free-module adjunction to the actual linear map R^(S)→M. Its image is the generated submodule with its epi–mono factorization. A reverse choice of generators is the point of the actual FreeCover(R,S) fibre, not an inverse to the span operation. For finite S use the actual finite-support/product comparison. For M the regular module R, this is the ideal-generation interface. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T033](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.modules_r@0`. **Formal implementer:** [009-algebraic-category-catalogue T060/T061/T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a19). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ModulesR.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For R∈Ob(Rings), Mod_R=ModuleCat R. Regular module R and V_n(R)=Fin(n)→R with coordinatewise module structure are objects of Mod_R. For q:R⟶_Rings S, restrictedRegular(R,S,q)∈Ob(Mod_R) has carrier U(S) and action (r,s)↦q(r)s.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T012](tasks.md), [025-modules-r T015](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.modules_r@0`, including `obj.modules.regular`, `obj.modules.vectors`, `obj.modules_r.restricted_regular`, `op.modules.zero`, `op.modules.scalar_action`, `lim.modules.product`, `obj.modules.linear_kernel`, `obj.modules.subobject_domain`, `obj.modules.subobject_ambient`, `incl.modules.chosen_subobject`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage FreeModule(R,n), vector, matrix, V.span(gens), matrix.right_kernel(), column_space(), basis_matrix(), solve_right, and native module hom by images of generators. Fix the row/column convention at the selected two-frame comparison: Sage row-module morphisms and our column coordinates are related by transpose, not by changing the abstract map.
  **After:** cas-dsl T172 and formal constructor/input child [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For K∈Ob(CommutativeRings), n∈ℕ and A∈U(Mat_n(K)), matrixLinearMap(A):V_n(K)⟶_Mod_K V_n(K). For admitted rectangular A:Fin(m)×Fin(n)→K, require its actual linear map V_n(K)⟶_Mod_K V_m(K) by matrix multiplication; a formula-defined function must supply the actual linearity admission.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.modules_r@0`, including `mor.modules.matrix_linear_map`, `mor.modules.row_linear_map`, `fun.modules.fibre_inclusion`, `mor.modules.linear_kernel_inclusion`, `mor.modules.kernel_inclusion`, `mor.modules.kernel_to_linear_kernel`, `mor.modules.linear_kernel_to_kernel`, `mor.modules.coimage_projection`, `mor.modules.image_inclusion`, `mor.modules.coimage_to_image`, `mor.modules.image_to_coimage`, `mor.modules.factor_thru_image`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/025-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [025-modules-r T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.modules_r@0`.
  **After:** T001, T002, the exact formal law/release child
  [T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T033.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T033 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** All finitely presented ℤ-modules, with their selected finite generators and relation maps, including mixed free and torsion summands. Include actual Hom, tensor, dual/evaluation, torsion, torsion-free quotient, selected splitting, point annihilator, solutions and induced maps on subobjects/quotients. These are elementary module operations on the admitted integral domain, independent of later research consumers. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T087](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.modules_r@1`. **Formal implementer:** [009-algebraic-category-catalogue T063/T064/T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a27). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ModulesR.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend linear maps, scalar actions, kernels/subobject maps, quotients and comparisons to the selected polynomial and integral domains. For L∈Ob(BilWForm(R)), its carrier M and value W are objects of Mod_R; on a:L⟶L' the two actual component maps M⟶_Mod_R M' and W⟶_Mod_R W'.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T001](tasks.md), [025-modules-r T012](tasks.md), [025-modules-r T015](tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.modules_r@1`, including `obj.modules.formed_carrier`, `obj.modules.formed_values`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native QQ[x] and its derivative and constants map. For integral selected finite presentations use the existing Sage Extensions presentation implementation, including cokernel_morphism, cokernel_projection, presentation_matrix, subobject_on, free_resolution and its PID kernel/preimage implementation. Built-in Sage FGP_Module supports integer presentations; the selected presentation implementation extends the actual interface beyond it.
  **After:** cas-dsl T172 and formal constructor/input child [T063](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend linear maps, scalar actions, kernels/subobject maps, quotients and comparisons to the selected polynomial and integral domains. For L∈Ob(BilWForm(R)), its carrier M and value W are objects of Mod_R; on a:L⟶L' the two actual component maps M⟶_Mod_R M' and W⟶_Mod_R W'.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T002](tasks.md), [025-modules-r T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.modules_r@1`, including `mor.modules.formed_carrier_map`, `mor.modules.formed_value_map`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T064](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/025-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [025-modules-r T003](tasks.md), [025-modules-r T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.modules_r@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T087.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T087 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** Extend the ordinary presentation operations to the selected exact polynomial coefficient and polynomial-quotient rings needed by the original research consumers, with actual relation maps, chosen syzygies and their universal comparisons. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T117](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.modules_r@2`. **Formal implementer:** [009-algebraic-category-catalogue T066/T067/T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T066](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T067](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#025-modules-r-a29). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.ModulesR.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the later admitted polynomial-coefficient finite presentations extend the ordinary tensor and Hom calculus with actual relation and evaluation maps. For the specified derived operations use the selected resolution and degree observation; retain syzygy inclusions and the actual comparison.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T004](tasks.md), [025-modules-r T012](tasks.md), [025-modules-r T015](tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.modules_r@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Select Sage Extensions existing presentation module: torsion_submodule(), torsion_free_quotient_projection(), annihilator_of(x), free_resolution(steps), presentation_matrix(), and its existing Hom/dual/evaluation and tensor operations in pure/modules.py. Use the actual selected presentation and module_generator labels, not an isomorphic module picked by invariant factors.
  **After:** cas-dsl T172 and formal constructor/input child [T066](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For finite presentations on the admitted exact commutative polynomial and quotient domains retain the fibre-dimension function on Spec R, and its comparison with local rank on the actual locally free locus; extend the ordinary maps and tensor/Hom operations of @1 on their selected coefficient domains. Use the actual arbitrary scalar-change presentation, Fitting ideal extension and localized trivialization of Core(Mod_R)@2.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T005](tasks.md), [025-modules-r T007](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.modules_r@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T067](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/025-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [025-modules-r T006](tasks.md), [025-modules-r T008](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T009 Publish and integrate the complete `cat.modules_r@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T117.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T117 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Narrow public interface: selected-linear-inputs

**Complete receiving scope:** Elementary scalar, module and supplied-map inputs. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** The exact initial scalar/coordinate/supplied-map domains of Sets@3 and Modules@0: rational finite-dimensional modules, integer regular/finite-free modules and the admitted finite-residue regular modules, including zero dimensions. A supplied group or linear map keeps its declared domain, codomain and preservation evidence. No full tensor, power, free-algebra, module-version or group-version algorithm is required.

**Exact mathematical source:** [009-algebraic-category-catalogue T174/T175/T176](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-linear-inputs). The public
families include `obj.modules.regular`, `obj.modules.vectors`, `op.modules.zero`, `op.modules.scalar_action`, `obj.sets.module_morphisms`, `obj.sets.group_morphisms`, `mor.modules.matrix_linear_map`, `mor.modules.rectangular_linear_map`, `mor.modules.row_linear_map`, `fun.modules.underlying`, `fun.modules.additive_group`, `fun.modules.fibre_inclusion`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 10: T010

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_linear_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_linear_inputs.py::test_linear_input_contract`.

Construct V_0(Q), V_3(Q), Regular(Z), and the regular residue module Z/6 restricted along Z→Z/6. Check zero in each actual module and 7•[1]=[1] in the restricted residue module. For A=[[1,2,0],[0,1,1]], obtain a Q-linear map Q³→Q²; at v=(3,−1,2), its output is (1,1). Its first-row map lands in Regular(Q) and returns1. Reject a mismatched scalar base or vector length; do not relabel Q¹ as Q without the declared comparison.

- [ ] T010 Bind the actual law-bearing scalar/group input objects and operations in formal009 T174, Regular(R), V_n(R), and restrictedRegular(R,S,q) with r•s=q(r)s. Bind zero_M:1→U(M), scalar action and the actual underlying/additive/fibre-inclusion projections. Bind the genuine module/group morphism object, application and admission of a supplied map, and the rectangular, square and row-map constructor inputs. Zero is an element-producing operation; it is not Sage’s unrelated is_zero parent predicate and does not wait for that repair or algebra powers. The exact restricted-regular input is obj.modules_r.restricted_regular, CasCatalogue.Modules.IntegerResidueModules.restrictedRegularModule : (R S : RingCat) → (R ⟶ S) → ModuleCat R. Its public q is an actual ring morphism, with the existing reindex/map comparison.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate), [009-algebraic-category-catalogue T174](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), [contract001 T023/T027/T032/T033](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 11: T011

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_linear_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_linear_inputs.py::test_linear_map_contract`.

Check addition and scalar preservation on the supplied maps, identity/composition on nonzero points and zero-dimensional endpoints, and both directions of each coordinate comparison. Admit the actual quotient hom Z/6→Z/3 and reject a supplied function that violates its relation or addition. Reject a formula with a nonzero constant offset as a linear map even when source/target dimensions agree. These are owner-local public fixtures, independent of protected CAS expected answers.

- [ ] T011 For A with m rows and n columns, return the actual linear map V_n(R)→V_m(R), v↦A.mulVec(v); the one-row specialization has Regular(R) as its declared target and uses the published comparison. Return actual linear/group maps, not their coordinate summaries. Check zero/scalar naturality and restriction along q, identity/composition, application and both vector-coordinate comparison inverses. Admission retains the supplied function only with its actual additive/scalar or group-law preservation.
  **After:** T010, [009-algebraic-category-catalogue T175](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 12: T012

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_linear_inputs.py, README.md, specs/025-modules-r/tasks.md

**Exact semantic case to implement:** `tests/public_contracts/test_selected_linear_inputs.py::test_linear_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

- [ ] T012 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T011, [009-algebraic-category-catalogue T176](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.

## Narrow public interface: selected-module-constructions

**Complete receiving scope:** Selected kernels, images, spans and rank comparisons. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** The selected exact finite matrix/submodule domain required by Sets@3, with rational finite generating families and the stated scalar hypotheses. Preserve the Nontrivial scalar assumption of the current natural-rank observation and the field hypothesis of span dimension. This is a complete narrow kernel/image/span interface, not the whole quotient, tensor, Hom or presented-module version.

**Exact mathematical source:** [009-algebraic-category-catalogue T177/T178/T179](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-module-constructions). The public
families include `obj.modules.linear_kernel`, `mor.modules.linear_kernel_inclusion`, `mor.modules.kernel_inclusion`, `mor.modules.kernel_to_linear_kernel`, `mor.modules.linear_kernel_to_kernel`, `fun.arrows_modules.image`, `fun.arrows_modules.kernel`, `fun.modules.rank`, `obj.modules.subobject_domain`, `obj.modules.subobject_ambient`, `mor.sets.matrix_ker`, `mor.sets.span`, `mor.sets.span_dim`, `mor.sets.matrix_rank`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 13: T013

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_module_constructions.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_module_constructions.py::test_selected_submodules`.

For A=[[1,2,0],[0,1,1]] over Q, construct the actual kernel, image and both inclusions; verify that (−2,1,−1) maps to zero and that the image corestriction followed by inclusion is A. Include the zero map, a zero-dimensional endpoint and the empty generating family. Two presentations spanning the same plane must supply actual comparison maps; two different planes of the same dimension must remain different selected subobjects.

- [ ] T013 Use the actual selected linear map to construct its kernel with inclusion, image with epi corestriction and mono inclusion, and the span of an actual finite generating family with its selected inclusion. Return domain and ambient as actual module objects. Keep both endpoints of the existing categorical-kernel/linearKernel comparison and both comparison maps. Bind native Sage kernel/column-space/span routines and their actual inclusions; do not return only dimension or a basis list.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate), [009-algebraic-category-catalogue T177](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [contract001 T028](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 14: T014

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_module_constructions.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_module_constructions.py::test_kernel_image_span_maps`.

Use a nonidentity commuting square and check the kernel/image equations at actual public vectors, with identity/composition and a compatible-map factor. For each selected-kernel comparison check both composites and commutation with the original inclusion. Check span(S)≤N exactly when every supplied generator lies in N on this admitted domain, including a noncontained generator. Compare cardinal rank/dimension through their published maps and actual hypotheses; a matching integer alone never validates a subobject comparison.

- [ ] T014 For a commuting square (a,b), return the kernel map k with i_g∘k=a∘i_f and the image map with j_g∘imMap=b∘j_f, retaining their actual corestrictions. Supply the factor of every admitted zero composite through the chosen kernel and the required span restrictions. Check the two selected-kernel comparison inverses and inclusion equations. Compute rank through the published image/span→domain→core-rank composition; no separate cardinality proxy or matrix-rank forwarding port replaces it.
  **After:** T013, [009-algebraic-category-catalogue T178](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 15: T015

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_module_constructions.py, README.md, specs/025-modules-r/tasks.md

**Exact semantic case to implement:** `tests/public_contracts/test_selected_module_constructions.py::test_submodule_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

- [ ] T015 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T014, [009-algebraic-category-catalogue T179](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.
