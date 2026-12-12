# Tasks: Finite-rank free covers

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

**Domain:** Admit the finite n-indexed domains of indexed FreeCover@0, including n=0. A selected coordinate vector gives a map on Fin(n); extension and image retain the actual q and inclusion. Work jointly with the ideal and module image interfaces. The same mathematical cover is available through both admitted family presentations. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#workload-and-dependency-closure) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T098](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.free_cover@0`. **Formal implementer:** [005-catalogue-foundation-and-release T126/T127/T128](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
Its separate constructor/input task is [T126](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
map/action task is [T127](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and full-law release task is
[T128](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.FreeCover.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For R∈CommutativeRings and n∈ℕ, FreeCover(R,Fin(n)) has objects q:R^(Fin(n))↠M and the actual cover-preserving linear morphisms f. Compare the free source with R^n via the finite-index finite-support equivalence.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.free_cover@0`, including the Fin(n)-indexed free cover including n=0, relation kernel, selected coefficient lift and quotient comparison to the actual coker d, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse IndexedFreeCover@0 and actual finite-support comparison. Construct rectangular native matrix using images of the selected basis, not by inferring a matrix from rank; preserve actual linear map. Native Smith/kernel transformations supply comparison when integral.
  **After:** cas-dsl T172 and formal constructor/input child [T126](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For R∈CommutativeRings and n∈ℕ, FreeCover(R,Fin(n)) has objects q:R^(Fin(n))↠M and the actual cover-preserving linear morphisms f. Compare the free source with R^n via the finite-index finite-support equivalence.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [052-free-cover T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.free_cover@0`, including the finite-index finite-support comparison, actual augmentation/relation maps, matrix lift A with A(ker q) contained in ker r, and quotient descent. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T127](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/052-free-cover/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [052-free-cover T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.free_cover@0`.
  **After:** T001, T002, the exact formal law/release child
  [T128](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T098.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T098 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Finite-rank specialization of IndexedFreeCover@1 over its exact coefficient domains, including actual relation matrices and compatible lifts. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#workload-and-dependency-closure) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T111](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.free_cover@1`. **Formal implementer:** [005-catalogue-foundation-and-release T129/T130/T131](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
Its separate constructor/input task is [T129](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
map/action task is [T130](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and full-law release task is
[T131](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#052-free-cover-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.FreeCover.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The finite-index comparison realizes the @1 indexed free-cover operations for selected finite n,m and actual relation matrices.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [052-free-cover T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.free_cover@1`, including the finite-rank specialization of IndexedFreeCover@1 with actual relation matrices and compatible lifts, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse IndexedFreeCover@1 actual selected map and relation data, with explicit Fin(n) comparison. Sage Extensions presentation_matrix and selected free_resolution produce maps, The same Sage Extensions presentation and its Singular-backed morphisms supply the admitted exact polynomial domain at Modules@2. No duplicate finite-coordinate implementation.
  **After:** cas-dsl T172 and formal constructor/input child [T129](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: The finite-index comparison realizes the @1 indexed free-cover operations for selected finite n,m and actual relation matrices.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [052-free-cover T002](tasks.md), [052-free-cover T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.free_cover@1`, including the actual finite-index coordinate comparison and all relation/lift/descent maps required by IndexedFreeCover@1. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T130](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/052-free-cover/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_052_free_cover_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_052_free_cover_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [052-free-cover T003](tasks.md), [052-free-cover T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.free_cover@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T131](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T111.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T111 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
