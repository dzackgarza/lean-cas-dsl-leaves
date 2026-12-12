# Tasks: Boolean Algebras category implementation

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

**Domain:** The finite power object of a selected finite carrier is the admitted full Boolean algebra (Foundation/PowerSets, obj.boolean_algebras.power_set and fun.boolean_algebras.forget). Wire union, inter, diff, symm_diff and subset under op.boolean_algebras.* on actual elements of that power object. Retain the ambient, actual subset members and native extensional equality; complement is relative to that ambient. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T014](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.boolean_algebras@0`. **Formal implementer:** [005-catalogue-foundation-and-release T045/T046/T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
Its separate constructor/input task is [T045](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
map/action task is [T046](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and full-law release task is
[T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BooleanAlgebras.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For X∈Ob(Sets), BoolAlg.of(Set X)∈Ob(BooleanAlgebras) is the power Boolean algebra. Forget:BooleanAlgebras⥤Sets with actual Boolean homomorphism action.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.boolean_algebras@0`, including `obj.boolean_algebras.power_set`, `op.boolean_algebras.union`, `op.boolean_algebras.inter`, `op.boolean_algebras.diff`, `op.boolean_algebras.symm_diff`, `op.boolean_algebras.subset`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Sage Set wraps finite native extents and supplies union, intersection, difference, symmetric_difference and issubset; Subsets gives power enumeration. Use the selected ambient minus the subset for complement; no arbitrary finite Boolean-algebra atom algorithm is needed.
  **After:** cas-dsl T172 and formal constructor/input child [T045](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For X∈Ob(Sets), BoolAlg.of(Set X)∈Ob(BooleanAlgebras) is the power Boolean algebra. Forget:BooleanAlgebras⥤Sets with actual Boolean homomorphism action.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [007-boolean-algebras T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.boolean_algebras@0`, including `fun.boolean_algebras.forget`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T046](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/007-boolean-algebras/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [007-boolean-algebras T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.boolean_algebras@0`.
  **After:** T001, T002, the exact formal law/release child
  [T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T014.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T014 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Extend the subset operations to explicit finite subsets of named countable or algebraic ambient sets, and the admitted symbolic progression/image/predicate subsets of Sets@4. Use the actual selected decidable domains of the predicate interfaces for membership/equality/subset; do not replace these with a propositional truth-table comparison divorced from the ambient. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T076](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.boolean_algebras@1`. **Formal implementer:** [005-catalogue-foundation-and-release T048/T049/T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
Its separate constructor/input task is [T048](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
map/action task is [T049](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and full-law release task is
[T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#007-boolean-algebras-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.BooleanAlgebras.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend the same operations to the explicit finite subsets of named ambient objects and admitted symbolic subsets, preserving the actual chosen power object. Finite subsets of an infinite ambient are not closed under complement.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [007-boolean-algebras T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.boolean_algebras@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the same operations on finite subsets in named ambient domains and SymPy Union/Intersection/Complement/SymmetricDifference for admitted symbolic families. Preserve actual ambient even when the subset happens to be finite. Sets reference.
  **After:** cas-dsl T172 and formal constructor/input child [T048](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend the same operations to the explicit finite subsets of named ambient objects and admitted symbolic subsets, preserving the actual chosen power object. Finite subsets of an infinite ambient are not closed under complement.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [007-boolean-algebras T002](tasks.md), [007-boolean-algebras T004](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.boolean_algebras@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T049](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/007-boolean-algebras/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_007_boolean_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_007_boolean_algebras_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [007-boolean-algebras T003](tasks.md), [007-boolean-algebras T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.boolean_algebras@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T076.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T076 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
