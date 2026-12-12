# Tasks: Sets with a selected group action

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

**Domain:** Finite G and finite X with a selected action, actual equivariant maps, finite orbits and stabilizers, and finite free/cofree constructions. Execute finite-action-restriction-v0.cas in addition to group-actions-v0.cas, including its nonabelian S₃ free/cofree unit, counit, actual transpose, triangle and map-action controls, and orbit/fixed induced-map controls. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T142](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`Fun(BG,Sets)@0`. **Formal implementer:** [009-algebraic-category-catalogue T141/T142/T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T141](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T142](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#074-group-actions-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#074-group-actions-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#074-group-actions-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#074-group-actions-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#074-group-actions-sets-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.GroupActionsSets.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_074_group_actions_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_074_group_actions_sets_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Orbit:Fun(BG,Sets)→Sets is colimit, Fix is limit, and Triv:Sets→Fun(BG,Sets) is the constant trivial action. Retain orbit projection, fixed inclusion and both adjunctions Orbit⊣Triv⊣Fix; their other components identify the orbits and fixed points of a trivial action with its original set. Orbit acts by descent of an equivariant map; Fix by restriction. Triv preserves the actual underlying set and map (retain the carrier comparison when needed). For x compute the actual orbit inclusion and action evaluation a_x:U(G)→X, g↦gx. For y∈X the transporter fibre is the selected finite set pullback of a_x along y:*→X, with its inclusion into U(G); it can be empty. The stabilizer is the subgroup ({g:gx=x}↪G) at Subobjects(Groups)@0; its carrier compares by the defining maps to the fibre over x. If t belongs to the fibre over y, tG_x is the entire fibre, via h↦th with inverse g↦t⁻¹g. The equivariant comparison G/G_x≅G·x retains both directions. Do not return a single witness instead of the fibre or a stabilizer in the permutation image.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

- [ ] T001 Bind the native constructors and primitive computations for
  `Fun(BG,Sets)@0`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** implement the actual selected native routines and comparisons in [research.md](research.md), preserving every required result field. A separate `sage-extensions` implementer completes [T005–T008](https://github.com/dzackgarza/sage-extensions/blob/main/specs/001-cas-native-prerequisites/tasks.md) for the free/cofree S3 action layout and induced-map repair. Consume that committed native repair and its public API here; the leaf implementer does not implement the repair in the other repository.
  **After:** cas-dsl T172 and formal constructor/input child [T141](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), plus the published sage-extensions T005–T008 repair.
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_074_group_actions_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_074_group_actions_sets_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For selected G, objects are functors BG→Sets, i.e. actions ρ:G→Aut(X); maps are natural transformations, the equivariant functions. Evaluate action and map, identity and composition. For every selected group hom q:H→G (not necessarily injective), restriction q* is one functor independent of the acted object: it takes (X,ρ) to (X,ρq) and takes an equivariant f to the same underlying f on the restricted endpoints. Admit a supplied map on the full action equation f(gx)=gf(x).

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [074-group-actions-sets T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `Fun(BG,Sets)@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T142](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/074-group-actions-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_074_group_actions_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_074_group_actions_sets_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [074-group-actions-sets T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `Fun(BG,Sets)@0`.
  **After:** T001, T002, the exact formal law/release child
  [T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T142.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T142 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
