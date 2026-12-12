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


### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For R∈Ob(Rings), Mod_R=ModuleCat R. Regular module R and V_n(R)=Fin(n)→R with coordinatewise module structure are objects of Mod_R. For q:R⟶_Rings S, restrictedRegular(R,S,q)∈Ob(Mod_R) has carrier U(S) and action (r,s)↦q(r)s.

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


### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend linear maps, scalar actions, kernels/subobject maps, quotients and comparisons to the selected polynomial and integral domains. For L∈Ob(BilWForm(R)), its carrier M and value W are objects of Mod_R; on a:L⟶L' the two actual component maps M⟶_Mod_R M' and W⟶_Mod_R W'.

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


### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_025_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_025_modules_r_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the later admitted polynomial-coefficient finite presentations extend the ordinary tensor and Hom calculus with actual relation and evaluation maps. For the specified derived operations use the selected resolution and degree observation; retain syzygy inclusions and the actual comparison.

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
