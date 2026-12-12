# Tasks: Sets category implementation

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

**Domain:** **finite extents and maps.** **Domain.** Explicit finite extents of the quoted-atom set Symbols (the mathematical set realized by Lean String, with decidable equality); allow empty sets, repetitions in literals and arbitrary labels. Every map between such finite extents is supplied by a total graph, including its actual domain and codomain. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T004](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@0`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T365/T366/T367](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T365](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T366](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T367](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For n∈ℕ, Fin(n) is the actual finite index object, with its points finPoint(n,k) for k<n, and actual selected bijections. The finite index may be empty. The domain of finPoint is the subobject k<n, not all pairs of naturals.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T027](tasks.md), [006-subobjects-sets T012](../006-subobjects-sets/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.sets@0`, including `obj.sets.fin`, `num.sets.fin`, `lit.sets.finite_subsets`, `obj.sets.finite_subsets`, `pow.sets`, `obj.sets.maps`, `graph.sets`, `meth.contains`, `meth.set_eq`, `meth.cardinality`, `obj.sets.terminal`, `lim.sets.terminal`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Sage Set for extensional finite atoms and FiniteSetMaps(A,B).from_dict for a total graph, with actual decoded points (not JSON strings). For non-endomap composition use the actual callable composite in FiniteSetMaps(A,C); same-endpoint maps admit native multiplication with selected action convention. Evaluate both maps in the inverse equations. The finite-map manual explicitly documents from_dict, domain, codomain and action.
  **After:** cas-dsl T172 and formal constructor/input child [T365](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: id_X : X ⟶ X; (f:X⟶Y,g:Y⟶Z) ↦ g∘f : X⟶Z; evaluation ev_{X,Y} : Y^X × X ⟶ Y; equality eq_{Y^X}:Y^X × Y^X ⟶ Ω. Evaluate at actual points and compare whole finite maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T001](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.sets@0`, including `mor.sets.equality`, `fun.sets.whole_subset`, `mor.sets.terminal`, `cmp.sets.singleton_terminal`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T366](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T002](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T003 Publish and integrate the complete `cat.sets@0`.
  **After:** T001, T002, the exact formal law/release child
  [T367](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T004.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T004 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** **finite universal objects.** Extend version 0 to Fin(n), finite residue carriers ZMod(n), n > 0, and finite extents of these carriers. Include finite products (also the empty product), tagged coproducts, power objects, subsets, direct images, and actual finite set algebra via the Boolean algebra interface. Include the actual projections, injections, inclusion and application of their maps. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T007](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@1`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T368/T369/T370](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T368](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T369](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T370](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For X,Y ∈ Ob(Sets), the coproduct cocone (S,i:X⟶S,j:Y⟶S), with the two disjoint injections, and copairing [a,b]:S⟶T for a:X⟶T,b:Y⟶T. For finite discrete diagrams retain every injection.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T001](tasks.md), [001-sets T024](tasks.md), [001-sets T027](tasks.md), [006-subobjects-sets T012](../006-subobjects-sets/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.sets@1`, including `obj.sets.fin`, `obj.sets.integers_mod`, `obj.sets.integers_mod_power`, `num.sets.fin`, `incl.sets.fin_integers_mod`, `lim.sets.product`, `lim.sets.diagram`, `colim.sets.coproduct`, `colim.sets.diagram`, `obj.sets.two_subsets`, `obj.sets.permutations`, `lim.sets.pullback`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse Sage cartesian_product, cartesian_projection, DisjointUnionEnumeratedSets(Family(...),keepkey=True), Subsets and native Set operations. For finite explicit values requiring native point construction, use the existing distinct-value FiniteEnumeratedSet parent and Subsets(X) for its power object, not an unordered Set wrapper as a Cartesian factor to be called.
  **Additional exact prerequisite:** native001 T024's complete finite cone/cocone/image/factor public release.
  **After:** cas-dsl T172 and formal constructor/input child [T368](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: rev_n : Fin(n) ⟶ Fin(n); finToResidue_n : Fin(n) ↪ ZMod(n), k ↦ its residue.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T002](tasks.md), [001-sets T004](tasks.md), [006-subobjects-sets T003](../006-subobjects-sets/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.sets@1`, including `mor.sets.fin_rev`, `mor.sets.diagram_limit_lift`, `mor.sets.diagram_limit_projection`, `mor.sets.diagram_colimit_desc`, `mor.sets.diagram_colimit_injection`, `mor.sets.direct_image`, `fun.sets.power_set`, `fun.sets.finite_subsets.direct_image`, `mor.sets.diagram_limit_map`, `mor.sets.diagram_colimit_map`, `fun.core_sets.two_subsets`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **Additional exact prerequisite:** native006 T003's complete Subobjects@0 public release for the adjunction continuation; the separate CAS Subobjects acceptance remains with its parent.
  **After:** T004 and formal map/action child [T369](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T003](tasks.md), [001-sets T005](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T006 Publish and integrate the complete `cat.sets@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T370](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T007.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T007 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** **named countable carriers and finite limits.** Extend the admitted named set constructors to naturals, integers and rationals, and their required finite products and powers (including products with empty factors). Distinguish finite and countably infinite cardinal results and retain the selected inclusions. Use Foundation/Objects, Morphisms, Finiteness, Algebra/NamedRings and NumberSystems. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T010](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@2`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T371/T372/T373](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T371](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T372](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T373](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a29), [A30](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a30), [A31](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a31), [A32](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a32), [A33](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a33), [A34](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a34), [A35](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a35), [A36](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a36). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The objects ℕ,ℤ,ℚ ∈ Ob(Sets) and actual monomorphisms ℕ↪ℤ, ℤ↪ℚ. Extend earlier operations to admitted named finite and countable domains, finite products with empty factors, and the selected inclusions.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T004](tasks.md), [001-sets T027](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.sets@2`, including `obj.sets.naturals`, `obj.sets.integers`, `obj.sets.rationals`, `incl.sets.naturals_integers`, `incl.sets.integers_rationals`, `obj.sets.cyclic_quotient`, `obj.sets.units`, `obj.sets.integer_square_bound`, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use ZZ, QQ, NN, Zmod, IntegerRange and the named parent maps. For RX04 restrict IntegerRange(-isqrt(B),isqrt(B)+1) for nonnegative B and use the empty extent otherwise; retain the subtype inclusion into ZZ. The square-bound equivalence follows by integer order. Cardinality of a named countable carrier uses its actual declared countability, not any Infinity value as a universal cardinal.
  **After:** cas-dsl T172 and formal constructor/input child [T371](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For n ∈ ℕ, Q_n = Multiplicative(ℤ/(nℤ)) ∈ Ob(Sets), retaining the selected quotient presentation; q_n:ℤ⟶Q_n sends k to [k]. The residue comparison belongs to the selected group isomorphism.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T005](tasks.md), [001-sets T007](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.sets@2`, including `fun.sets.list`, `mor.sets.cyclic_quotient_map`, `mor.sets.divide`, `fun.monoids.units`, `mor.sets.automorphism_forward`, `mor.sets.automorphism_backward`, `mor.sets.automorphism_evaluation`, `mor.sets.automorphism_inverse_evaluation`, `mor.sets.integer_square_bound_subset`, `mor.sets.integer_square_bound_admitted`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T372](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract map forms [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T006](tasks.md), [001-sets T008](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T009 Publish and integrate the complete `cat.sets@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T373](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T010.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T010 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 3

**Domain:** **exact algebraic maps on the concrete scalar and module domains.** **Domain.** Integers, rationals, finite residue rings, integer/rational univariate polynomials, finite-dimensional rational vector spaces, square matrices over rationals and finite residues as admitted by the individual operations. The complete [Version 3](spec.md#version-3) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T032](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@3`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T374/T375/T376](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T374](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T375](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T376](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a29), [A30](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a30), [A31](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a31), [A32](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a32), [A33](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a33), [A34](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a34), [A35](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a35), [A36](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a36), [A37](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a37), [A38](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a38), [A39](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a39), [A40](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a40), [A41](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a41), [A42](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a42), [A43](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a43), [A44](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a44), [A45](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a45), [A46](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a46), [A47](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a47), [A48](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a48), [A49](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a49), [A50](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a50), [A51](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a51), [A52](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a52), [A53](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a53), [A54](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a54), [A55](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a55), [A56](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a56). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V3`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 10: T010

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v3.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℕ⁺={n∈ℕ:n>0} and ℙ={p∈ℕ:Nat.Prime p} ∈ Ob(Sets), with their inclusions in ℕ. isPrime:ℕ⟶Ω; primeFactors:ℕ⁺⟶𝒫_fin(ℙ); multiplicity:ℕ⁺×ℙ⟶ℕ.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T007](tasks.md), [001-sets T027](tasks.md), [021-commutative-monoids T006](../021-commutative-monoids/tasks.md), [021-commutative-monoids T009](../021-commutative-monoids/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T010 Bind the native constructors and primitive computations for
  `cat.sets@3`, including `obj.sets.positive_naturals`, `obj.sets.primes`, `obj.sets.polynomials`, `obj.sets.nonzero_polynomials`, `obj.sets.degrees`, `incl.sets.naturals_degrees`, `obj.sets.polynomial_factorization_data`, `obj.sets.polynomial_factor_multisets`, `obj.sets.vectors`, `obj.sets.matrices`, `obj.sets.monics`, `bind.sets.finite_sum`, on each port's complete declared
  Version 3 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** For integer gcd use ZZ.ideal(family).gen() with nonnegative normalization or the native gcd(family) under the proved ideal comparison. Integer factor returns unit and (factor,exponent) pairs, not support alone. Use PolynomialRing, p.degree(), p(a), p.map_coefficients with the selected coefficient map, p.factor(), F.unit(), F.value(), p.roots(multiplicities=True). Preserve zero-degree bottom and root multiplicities.
  **After:** cas-dsl T172 and formal constructor/input child [T374](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 11: T011

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v3.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For R,S∈Ob(CommutativeRings) and φ:R⟶_CommRing S, eval_R:P_R×U(R)⟶U(R); eval_φ:P_R×U(S)⟶U(S), (p,a)↦eval₂(φ,a,p); map_φ:P_R⟶P_S. The generator is the point x_R:Fin(1)⟶P_R; coefficients_R:U(R)⟶P_R is Polynomial.C. Retain φ as a selected ring morphism.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T008](tasks.md), [001-sets T010](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T011 Connect the arrow actions and public continuations for
  `cat.sets@3`, including `mor.sets.gcd`, `mor.sets.nat_is_prime`, `mor.sets.nat_prime_factors`, `mor.sets.nat_multiplicity`, `mor.sets.polynomial_degree`, `mor.sets.polynomial_own_evaluation`, `mor.sets.polynomial_selected_evaluation`, `mor.sets.polynomial_map`, `mor.sets.polynomial_factors`, `mor.sets.polynomial_factorization`, `mor.sets.polynomial_factorization_unit`, `mor.sets.polynomial_factorization_factors`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 3](spec.md#version-3) requires
  them. **After:** T010 and formal map/action child [T375](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract map forms [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 12: T012

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v3.py::test_version_contract`.

Run the complete public contract for this exact Version 3: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T009](tasks.md), [001-sets T011](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T012 Publish and integrate the complete `cat.sets@3`.
  **After:** T010, T011 and the complete previous-version release T009, the exact formal law/release child
  [T376](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T032.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 3 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T032 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 4

**Domain:** **exact algebraic numbers and symbolic set/function domains.** Extend to the selected exact real-algebraic and complex-algebraic points of the actual reals/complexes and their polynomials. Retain the independently declared inclusions, exact algebraic value representation and chosen embeddings. Use NumberSystems mor.sets.complex_re/im/bar/abs, real_sqrt and complex_i, plus the admitted principal complex square root. The complete [Version 4](spec.md#version-4) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T048](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@4`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T377/T378/T379](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T377](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T378](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T379](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a29), [A30](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a30), [A31](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a31), [A32](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a32), [A33](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a33), [A34](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a34), [A35](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a35), [A36](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a36), [A37](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a37), [A38](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a38), [A39](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a39), [A40](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a40), [A41](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a41), [A42](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a42), [A43](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a43), [A44](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a44), [A45](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a45), [A46](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a46), [A47](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a47), [A48](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a48), [A49](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a49), [A50](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a50), [A51](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a51), [A52](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a52), [A53](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a53), [A54](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a54), [A55](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a55), [A56](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a56), [A57](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a57), [A58](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a58), [A59](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a59), [A60](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a60), [A61](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a61), [A62](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a62), [A63](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a63), [A64](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a64), [A65](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a65), [A66](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a66), [A67](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a67). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V4`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 13: T013

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v4.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v4.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℝ,ℂ∈Ob(Sets); monomorphisms ℚ↪ℝ and ℝ↪ℂ. Initially points with exact algebraic representations in the actual real/complex objects.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T010](tasks.md), [001-sets T027](tasks.md), [021-commutative-monoids T006](../021-commutative-monoids/tasks.md), [021-commutative-monoids T009](../021-commutative-monoids/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T013 Bind the native constructors and primitive computations for
  `cat.sets@4`, including `obj.sets.reals`, `obj.sets.complexes`, `incl.sets.rationals_reals`, `incl.sets.reals_complexes`, `obj.sets.mv_polynomials`, `obj.sets.krull_dimensions`, `incl.sets.naturals_krull_dimensions`, `pow.sets`, on each port's complete declared
  Version 4 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use AA and QQbar for exact algebraic values, rational embeddings, conjugation, re/im, abs and sqrt. For approximation use RealIntervalField(p)(AA value), exact rational endpoints via exact_rational(), choose rational in the interval and increase p until the required strict error relation holds.
  **After:** cas-dsl T172 and formal constructor/input child [T377](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 14: T014

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v4.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v4.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For commutative R and n∈ℕ, MvPolynomial(Fin(n),R) ∈ Ob(Sets); totalDegree_{n,R}:MvPolynomial(Fin(n),R)⟶ℕ; dim(A):1⟶WithBot(ℕ∞) for A∈Ob(CommutativeRings), with ℕ↪WithBot(ℕ∞). The dimension object is the extended natural order with a bottom, not an integer sentinel.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T011](tasks.md), [001-sets T013](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T014 Connect the arrow actions and public continuations for
  `cat.sets@4`, including `mor.sets.complex_re`, `mor.sets.complex_im`, `mor.sets.complex_bar`, `mor.sets.complex_abs`, `mor.sets.real_sqrt`, `mor.sets.complex_i`, `mor.sets.mv_total_degree`, `mor.sets.krull_dimension`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 4](spec.md#version-4) requires
  them. **After:** T013 and formal map/action child [T378](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract map forms [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 15: T015

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v4.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v4.py::test_version_contract`.

Run the complete public contract for this exact Version 4: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T012](tasks.md), [001-sets T014](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T015 Publish and integrate the complete `cat.sets@4`.
  **After:** T013, T014 and the complete previous-version release T012, the exact formal law/release child
  [T379](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T048.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 4 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T048 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 5

**Domain:** **polynomial differentials and elementary analytic maps.** **Domain.** Rational univariate polynomials, their actual Kähler differential module and constant submodule, and the admitted real function expressions of the spike: polynomial functions, sin, cos, exp, the punctured sinc/reciprocal expressions at the selected limit domains, and the specified continuous/smooth functions and intervals. The complete [Version 5](spec.md#version-5) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T091](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@5`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T380/T381/T382](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T380](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T381](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T382](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T026: Kähler differential values](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T030: Analytic points and binder callables](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a29), [A30](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a30), [A31](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a31), [A32](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a32), [A33](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a33), [A34](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a34), [A35](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a35), [A36](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a36), [A37](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a37), [A38](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a38), [A39](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a39), [A40](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a40), [A41](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a41), [A42](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a42), [A43](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a43), [A44](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a44), [A45](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a45), [A46](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a46), [A47](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a47), [A48](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a48), [A49](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a49), [A50](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a50), [A51](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a51), [A52](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a52), [A53](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a53), [A54](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a54), [A55](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a55), [A56](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a56), [A57](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a57), [A58](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a58), [A59](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a59), [A60](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a60), [A61](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a61), [A62](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a62), [A63](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a63), [A64](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a64), [A65](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a65), [A66](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a66), [A67](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a67), [A68](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a68), [A69](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a69), [A70](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a70), [A71](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a71), [A72](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a72), [A73](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a73), [A74](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a74). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V5`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 16: T016

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v5.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v5.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: EReal=ℝ∪{−∞,+∞} and I_∞={−∞,+∞} as its subtype ∈ Ob(Sets); actual inclusions ℝ↪EReal and I_∞↪EReal, ±∞:1⟶I_∞. For a:1⟶ℝ, P_a={t∈ℝ:t≠a} ∈ Ob(Sets), with inclusion; if a is the zero point, P_a↪ℝ^× by Units.mk0.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T013](tasks.md), [001-sets T027](tasks.md), [021-commutative-monoids T006](../021-commutative-monoids/tasks.md), [021-commutative-monoids T009](../021-commutative-monoids/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T016 Bind the native constructors and primitive computations for
  `cat.sets@5`, including `obj.sets.kaehler_polynomials`, `obj.sets.continuous_maps`, `obj.sets.smooth_maps`, `bind.sets.integral`, `obj.sets.extended_reals`, `incl.sets.reals_extended_reals`, `obj.sets.infinities`, `obj.sets.punctured_line`, `incl.sets.punctured_units`, `obj.sets.convergent_maps`, `obj.sets.convergent_maps_at_infinity`, `bind.sets.limit`, on each port's complete declared
  Version 5 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use QQ[x].derivative() and .integral() for polynomial coordinate operations; retain the actual differential and fibre of the derivative, not merely its coordinate. Reuse backends/sage_symbolic.py's function_of/binder construction for elementary analytic expressions.
  **After:** cas-dsl T172 and formal constructor/input child [T380](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T026: Kähler differential values](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T030: Analytic points and binder callables](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 17: T017

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v5.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v5.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: sin,cos,exp:ℝ⟶ℝ; π:1⟶ℝ; C={continuous ℝ→ℝ maps}, S={smooth ℝ→ℝ maps} ∈ Ob(Sets) using the actual formal function objects. smoothDerivative:S⟶S and smoothContinuous:S⟶C.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T014](tasks.md), [001-sets T016](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T017 Connect the arrow actions and public continuations for
  `cat.sets@5`, including `mor.sets.polynomial_differential`, `mor.sets.kaehler_coordinate`, `mor.sets.kaehler_from_coordinate`, `mor.sets.kaehler_dx`, `mor.sets.kaehler_scale`, `mor.sets.polynomial_derivative`, `mor.sets.kaehler_primitives`, `mor.sets.real_sin`, `mor.sets.real_cos`, `mor.sets.real_exp`, `mor.sets.real_pi`, `mor.sets.smooth_derivative`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 5](spec.md#version-5) requires
  them. **After:** T016 and formal map/action child [T381](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract map forms [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 18: T018

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v5.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v5.py::test_version_contract`.

Run the complete public contract for this exact Version 5: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T015](tasks.md), [001-sets T017](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T018 Publish and integrate the complete `cat.sets@5`.
  **After:** T016, T017 and the complete previous-version release T015, the exact formal law/release child
  [T382](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T091.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 5 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T091 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 6

**Domain:** **exact callable coefficient families and series.** Extend the admitted formal series over Z, Q and R at the actual supported coefficient domains. Use obj.sets.power_series, mor.sets.power_series_coefficient, power_series_of_coefficients, taylor_expansion and bind.sets.power_series_sum, with the selected ring and topological additive-monoid parameters. The complete [Version 6](spec.md#version-6) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T051](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.sets@6`. **Formal implementer:** [001-catalogue-inputs-for-the-cas T383/T384/T385](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
Its separate constructor/input task is [T383](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md),
map/action task is [T384](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and full-law release task is
[T385](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T026: Kähler differential values](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T030: Analytic points and binder callables](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a15), [A16](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a16), [A17](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a17), [A18](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a18), [A19](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a19), [A20](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a20), [A21](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a21), [A22](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a22), [A23](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a23), [A24](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a24), [A25](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a25), [A26](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a26), [A27](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a27), [A28](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a28), [A29](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a29), [A30](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a30), [A31](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a31), [A32](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a32), [A33](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a33), [A34](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a34), [A35](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a35), [A36](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a36), [A37](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a37), [A38](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a38), [A39](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a39), [A40](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a40), [A41](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a41), [A42](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a42), [A43](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a43), [A44](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a44), [A45](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a45), [A46](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a46), [A47](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a47), [A48](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a48), [A49](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a49), [A50](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a50), [A51](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a51), [A52](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a52), [A53](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a53), [A54](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a54), [A55](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a55), [A56](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a56), [A57](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a57), [A58](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a58), [A59](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a59), [A60](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a60), [A61](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a61), [A62](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a62), [A63](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a63), [A64](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a64), [A65](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a65), [A66](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a66), [A67](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a67), [A68](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a68), [A69](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a69), [A70](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a70), [A71](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a71), [A72](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a72), [A73](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a73), [A74](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a74), [A75](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a75), [A76](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a76), [A77](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a77), [A78](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#001-sets-a78). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Sets.V6`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The three ordinary native selectors below must check those clauses through
the public binding on every port's declared admitted inputs; the displayed
separating examples do not replace the remaining rows. The mathematical
statements and exact parameter types stay at the linked formal owner.

### Unit 19: T019

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v6.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v6.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For commutative R, S_R=PowerSeries R ∈ Ob(Sets); for the selected c:ℕ⟶U(R), ofCoefficients_c:1⟶S_R; coefficient_R:S_R×ℕ⟶U(R); taylor:S×ℝ⟶S_ℝ with S the actual smooth-map object. The generator is t_R:Fin(1)⟶S_R; constants_R:U(R)⟶S_R is PowerSeries.C. Retain the actual callable coefficients and captured mathematical values.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Use the constructor selector above; an actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T016](tasks.md), [001-sets T027](tasks.md), [021-commutative-monoids T006](../021-commutative-monoids/tasks.md), [021-commutative-monoids T009](../021-commutative-monoids/tasks.md), [025-modules-r T012](../025-modules-r/tasks.md), [025-modules-r T015](../025-modules-r/tasks.md), [031-bil-wform T012](../031-bil-wform/tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T019 Bind the native constructors and primitive computations for
  `cat.sets@6`, including `obj.sets.power_series`, `obj.sets.summable_families`, `bind.sets.real_series`, `bind.sets.complex_series`, `bind.sets.power_series_sum`, on each port's complete declared
  Version 6 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Sage LazyPowerSeriesRing(R,'t')(callable,valuation=0), coefficient(n), truncate(n) and change_ring are documented lazy-series calls. A finite observation in R[[t]]/(t^n) uses those coefficients and the actual quotient map; O(t^n) alone is not an exact series. RX09 support has a single contributing degree per term; compute its coefficient via that declared support, not finite sampling as proof of summability.
  **After:** cas-dsl T172 and formal constructor/input child [T383](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T025: Bottom-valued polynomial degree](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T026: Kähler differential values](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T027: Matrix values and row maps](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T028: Infinite subsets and spans](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T029: Finite binder requests](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T030: Analytic points and binder callables](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T031: Products with an infinite factor](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit`, plus the real focused public invocation
  of each newly bound primitive under feature 000 T001. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 20: T020

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v6.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v6.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For commutative R, S_R=PowerSeries R ∈ Ob(Sets); for the selected c:ℕ⟶U(R), ofCoefficients_c:1⟶S_R; coefficient_R:S_R×ℕ⟶U(R); taylor:S×ℝ⟶S_ℝ with S the actual smooth-map object. The generator is t_R:Fin(1)⟶S_R; constants_R:U(R)⟶S_R is PowerSeries.C. Retain the actual callable coefficients and captured mathematical values.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The arrow selector above checks these fixed statements and the stated invalid controls; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [001-sets T017](tasks.md), [001-sets T019](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T020 Connect the arrow actions and public continuations for
  `cat.sets@6`, including `mor.sets.power_series_of_coefficients`, `mor.sets.power_series_coefficient`, `mor.sets.taylor_expansion`, `mor.sets.successor_power_series_terms`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 6](spec.md#version-6) requires
  them. **After:** T019 and formal map/action child [T384](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and the published contract map forms [T032: Closed points in morphism positions](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** `just test-commit` and focused real invocation of the
  returned maps through feature 000 T001. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 21: T021

Paths: leaves.json, README.md, specs/001-sets/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_001_sets_v6.py

**Exact semantic case to implement:** `tests/public_contracts/test_001_sets_v6.py::test_version_contract`.

Run the complete public contract for this exact Version 6: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [001-sets T018](tasks.md), [001-sets T020](tasks.md). These completed native interfaces are prerequisites to this unit; they preserve the constructor/action/release phase of the corresponding formal declaration dependencies.

- [ ] T021 Publish and integrate the complete `cat.sets@6`.
  **After:** T019, T020 and the complete previous-version release T018, the exact formal law/release child
  [T385](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T051.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 6 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T051 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Complete finite cone, cocone and image interface

This interface supplies [cas-dsl T175](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md) after the mono/Arrow/Over
interface [006 T010–T012](../006-subobjects-sets/tasks.md). It preserves the
actual selected finite limits, colimits, image corestrictions and
containment-admitted factors already required by Sets@1, including the
necessary effective finite quotient continuation. It does not require or
close the full Subobjects adjunction, Quotients@0 or Sets@1 version.
A separate formal implementer supplies [001 T434/T435/T436](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).

### Unit 22: T022

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_finite_cones_images.py, :(glob)records/timing/**

- [ ] T022 Bind the complete selected finite-diagram cone/cocone and image
  construction interface using the existing actual native computations in
  [Sets research](research.md#version-1). **After:** cas-dsl T172,
  native006 T012 and formal001 T434. Its actual public producer release is
  sufficient; this native task does not wait on CAS T174's protected
  consumer acceptance. **Exact semantic case to
  implement:** `tests/public_contracts/test_finite_cones_images.py::test_cones_cocones_images`.
  For each admitted finite diagram, obtain its actual apex and every leg
  through the public cone/cocone interface, including the empty diagram.
  For each actual finite f:X→Y, return I,e:X→I,i:I→Y and invoke them to
  check i∘e=f, e surjective and i injective. Retain its actual finite
  kernel-pair quotient q:X→Q for the required coimage continuation.
  Include noninjective f and
  nonsurjective f. No unrelated equal-size carrier or stored diagram recipe
  replaces the selected apex, legs or image maps. **Acceptance:** complete
  typed native results for the full finite restriction, including its named
  finite carriers and required quotient data. **Commit check:** `just
  test-commit` plus that exact public case.

### Unit 23: T023

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_finite_cones_images.py, :(glob)records/timing/**

- [ ] T023 Bind all compatible finite cone/cocone mediators,
  natural-transformation actions, image corestrictions and
  containment-admitted mono factors. **After:** T022 and formal001 T435.
  **Exact semantic case to implement:**
  `tests/public_contracts/test_finite_cones_images.py::test_mediators_and_mono_factors`.
  Check every selected projection equation p_j∘m=a_j and injection equation
  m∘i_j=b_j; on finite actual maps verify the uniquely specified map and its
  identity/composition action. For a selected mono j:S→Y and h:X→Y whose
  image is contained in j, return the unique k:X→S and check j∘k=h.
  Reject an incompatible cone/cocone and an h whose image is not contained.
  Include the effective finite quotient and its actual descent/equivalence
  relation continuation where the selected colimit requires it. For the
  image/coimage data of f, return the actual comparison c:Q→I with
  c∘q=e and its inverse d:I→Q; check d∘c=id_Q and c∘d=id_I by invoking
  those maps. Equal cardinalities do not establish this comparison.
  **Acceptance:** returned mediators and factors remain callable on their
  exact public endpoints and satisfy all the formal defining equations;
  there is no unconditional partial factor or inheritance fallback.
  **Commit check:** `just test-commit` plus that exact public case.

### Unit 24: T024

Paths: leaves.json, README.md, specs/001-sets/tasks.md, tests/public_contracts/test_finite_cones_images.py, :(glob)records/timing/**

- [ ] T024 Publish the complete selected finite cone/cocone/image/factor
  interface. **After:** T022/T023 and formal001 T436. **Exact semantic case
  to implement:** `tests/public_contracts/test_finite_cones_images.py::test_published_interface`.
  A fresh public consumer pins the actual formal/contract/native tuple and
  executes all constructed objects, returned legs, mediators, image maps,
  coimage/image comparisons in both directions, factors and specified invalid cases above over the complete admitted
  finite domain. **Acceptance:** publish the revision only after that entire
  public interface passes. Cas-dsl T175 then pins it and completes its
  protected acceptance; this producer does not wait on T175. Full Sets@1,
  Subobjects@0, Slice@0 and Quotients@0 retain every broader obligation.
  **Commit check:** `just test-commit`. **Milestone push check:** `just
  test-push` plus the complete public interface case. **Consumers:**
  cas-dsl T175 and the full receiving versions below.

## Narrow public interface: selected-predicate-inputs

**Complete receiving scope:** Selected finite extents, core squares and predicate evaluation. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** Finite extents with supplied inclusions and decidable point equality, including finite subsets of the actual Symbols ambient. The ambient may be infinite. Supplied ambient/domain isomorphisms must already be public, typed, and supplied with both inverses; this interface does not search for infinite isomorphisms or decide arbitrary infinite predicate equality.

**Exact mathematical source:** [005-catalogue-foundation-and-release T195/T196/T197](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-predicate-inputs). The public
families include `mor.sets.extent`, `cat.core_sets`, `cat.subobjects_sets`, `cat.core_subobjects_sets`, `fun.sets.whole_subset`, `fun.subobjects_sets.domain`, `fun.subsets.point_predicates`, `fun.subsets.subset_predicates`, `fun.subsets.contains`, `fun.subsets.set_eq`, `meth.contains`, `meth.set_eq`, `fun.sets.cardinality`, `meth.cardinality`, `mor.core_sets.specified_iso`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 25: T025

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_predicate_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_predicate_inputs.py::test_extent_input_contract`.

Use a finite subset of Symbols containing two distinct decoded Unicode atoms and a repeated literal occurrence, plus the empty subset. Check its actual extent, mono inclusion and membership at a member and an excluded atom; subset equality ignores order/repetition while the literal remains a point of the finite power object. Construct a differently labelled finite domain with the same selected inclusion image. Reject a noninjective inclusion rather than accepting equal cardinalities.

- [ ] T025 Bind the actual Symbols/literal and finite-subset inputs published by formal001 T365/A01 before admitting them here. Reuse core089 finite objects/maps and native006 T012 selected mono/square machinery. Supply the finite extent and its actual inclusion into the selected ambient, including Symbols, and the genuine public predicate objects/evaluation boundaries. Preserve the distinction between a finite-subset point, its extent object and its mono inclusion. Generic Core/Elements objects and whole/domain actions execute their checked public bodies; add no packet or special Contains forwarding port.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate), [005-catalogue-foundation-and-release T195](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), [006-subobjects-sets T012](../006-subobjects-sets/tasks.md), [001-catalogue-inputs-for-the-cas T365](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 26: T026

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_predicate_inputs.py

**Exact semantic case to implement:** `tests/public_contracts/test_selected_predicate_inputs.py::test_predicate_actions`.

Over the identity of Symbols, use an explicit relabelling isomorphism between two selected domains and evaluate both inverse composites and inclusion squares. Separately use a nonidentity supplied bijection between two finite ambients and verify predicate evaluation after inverse transport at every point and finite subset. Reject a noncommuting square and an alleged inverse that satisfies only one equation. No missing ambient map is inferred from labels or cardinality.

- [ ] T026 For a supplied core square (a:E≅E′, b:X≅X′), verify b∘i=j∘a and both inverse-square equations. Invoke the published point-predicate action p↦p∘b⁻¹ and subset-predicate action P↦(A↦P(b⁻¹[A])) through the common evaluator, then evaluate Contains and SetEq on actual points/subsets. Whole maps f to the genuine square (f,f); domain returns the actual domain map. Preserve the selected Core(Sets) cardinality action and exact method/functor reference identities.
  **After:** T025, [005-catalogue-foundation-and-release T196](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

### Unit 27: T027

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_predicate_inputs.py, README.md, specs/001-sets/tasks.md

**Exact semantic case to implement:** `tests/public_contracts/test_selected_predicate_inputs.py::test_predicate_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

- [ ] T027 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T026, [005-catalogue-foundation-and-release T197](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** `just test-commit` and the exact focused public selector
  above. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.
