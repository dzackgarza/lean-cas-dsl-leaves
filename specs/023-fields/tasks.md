# Tasks: Fields category implementation

> **These tasks are not implemented from this file.** The work on this category is in the generated tasks of the features [094](../094-version-2/spec.md), [095](../095-version-3/spec.md), [096](../096-version-4/spec.md) and [097](../097-version-5/spec.md), one task for each group of catalogue items. The records below are kept because they name the engine routines, the bindings and the hand-computed cases of this category, which a generated task uses as its source. The old tasks of the other repositories that they cite are listed with their successors in [earlier-task-records.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md) of cas-dsl and in the files `replaced-tasks.md` of lean-categories.

**Owner:** a separate native implementer in lean-cas-dsl-leaves. Follow the
[shared task rules](../README.md#implementation-task-rules), this category's
[specification](spec.md) and [native research](research.md). Formal and contract
work uses separate implementers at the exact receiving tasks below.

**Gate:** all full-version tasks require [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The [minimal witness](../089-core-transport-witnesses/tasks.md) does not close
these tasks. Reuse valid code; a wholly formal/derived interface needs no
fabricated native port. Each version owes every API row through that version
on that port's declared admitted inputs, plus the per-port extensions
explicitly required by the version, not only the operations named below.

## Version tasks

The independently fixed inputs and expected equations below are authored
planning requirements, not observed native outputs or protected CAS fixtures.
The assigned implementer writes each named ordinary public-contract case
before its affected native implementation, then runs that exact node through
feature000 T001's existing focused route and the actual registered process.
The fixed samples separate wrong endpoints, maps and admission decisions;
they do not prove the unbounded declared domain. The selected algorithm and
binding correspondence must establish that complete domain as specified below.
Complete version qualification stays at the release milestone, while each
working-step command selects only its fixed case on the prepared tuple.

## Version 0

**Domain:** The rational field and prime-residue fields with actual primality evidence (Fields, PrimeResidueFields and clf.commutative_rings.field). Exact addition/multiplication/inverses and division on admitted nonzero inputs; retain the corresponding ring, actual numerator/denominator and quotient/inclusion maps. A nonprime residue ring is not a field merely because a particular element is invertible. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T030](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.fields@0`. **Formal implementer:** [009-algebraic-category-catalogue T045/T046/T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T045](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T046](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a03). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Fields.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use Sage QQ and selected prime-residue field parents, with actual primality and nonzero-to-unit admission. A nonprime residue ring cannot become a field because one particular element has an inverse.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℚ as a field object; for p∈ℕ with Nat.Prime p the actual prime residue field ZMod p∈Ob(Fields). Classifier forget:Fields⥤CommutativeRings on objects and actual field homomorphisms.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** AdmitQQ andZ/5 as fields; rejectZ/6 and the zero ringZ/1. InQQ require inverse(2/3)=3/2 and inZ/5 inverse2=3, with actual unit values and inclusions. Zero does not enter either field's nonzero-unit domain.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v0.py::test_working_constructor`. Request QQ as a field and admit its actual nonzero point2/3. Its selected inverse returns3/2; retain that returned point and multiply by the original2/3, obtaining the unit1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.fields@0`, including `obj.fields.rationals`, `obj.fields.prime_residues`, `clf.commutative_rings.field`, `op.groups.inverse`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage QQ and GF(p) or selected Zmod(p) field refinement, native nonzero test and inverse, actual field embeddings. The unit point includes inverse and underlying value; no division by zero or by arbitrary nonunit.
  **After:** cas-dsl T172 and formal constructor/input child [T045](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For K∈Ob(Fields), the selected unit domain U(K)^×; inversion is the Groups inverse map on the actual units group, and its composite with the inclusion gives U(K)^×⟶U(K). Division is divide:U(K)×U(K)^×⟶U(K). The nonzero-element refinement uses its actual unit admission.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [023-fields T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Invoke division(2/3)/(4/5)=5/6 and the exact integer-coefficient map intoZ/5. Check both inverse equations and the selected ring/field carrier comparison; an input from an unrelated scalar parent rejects instead of native coercion.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v0.py::test_working_action`. Request the actual field division (2/3)/(4/5). Retain the resulting rational point5/6 and inspect its selected numerator/denominator, obtaining5 and6 in the same rational field. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.fields@0`, including `mor.sets.divide`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T046](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/023-fields/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [023-fields T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete rational and prime-residue arithmetic, selected inclusions/quotient maps and all nonzero admission boundaries. Neither a nonunit inverse nor a false field refinement can be hidden by native exceptions.

**Mandatory release identity control:** implement `tests/public_contracts/test_023_fields_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_023_fields_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_023_fields_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request QQ as a field and admit its actual nonzero point2/3. Its selected inverse returns3/2; retain that returned point and multiply by the original2/3, obtaining the unit1. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.fields@0`.
  **After:** T001, T002, the exact formal law/release child
  [T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T030.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T030 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** The selected distinct finite-field presentations F9x and F9y, actual generator images and nonidentity comparison maps, including both inverse compositions and coefficient compatibility. Use the existing registered presentation declarations; do not identify two fields or their generators solely by order. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T071](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.fields@1`. **Formal implementer:** [009-algebraic-category-catalogue T048/T049/T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T048](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T049](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a06). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Fields.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the specified finite-field/quotient presentations and explicit generator-image homomorphisms, with their actual inverse and coefficient maps. An engine-canonical field requires the declared comparisons; field order alone supplies no map.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The selected F9x and F9y field refinements of the two actual quotient rings, with their admitted isomorphism in Fields and both actual directions. Constants and generator actions follow the actual underlying ring maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [021-commutative-monoids T007](../021-commutative-monoids/tasks.md), [023-fields T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** As an independent same-order control, takeF=F3[a]/(a²+1) andE=F3[b]/(b²+b+2), and the selected mapφ(a)=b+2 with inverseψ(b)=a+1. These satisfy both defining relations. Also constructQ(i) with its actual rational coefficient map and chosen generator; retain the source's namedF9x/F9y presentations and their stipulated maps as separate complete obligations.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v1.py::test_working_constructor`. Request the independently supplied presentation E=F3[b]/(b²+b+2) as the selected finite field. Retain the actual generator class b and square it, obtaining2b+1 at E, not a generator identified only by field order. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_023_fields_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.fields@1`, including `clf.commutative_rings.field`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Select Sage finite field/quotient parent for the actual polynomial presentation; use explicit generator image hom to other parent and actual inverse, preserving coefficients. GAP GF(p^d) and Oscar finite fields offer field arithmetic, but replacing chosen quotient with engine canonical field requires additional explicit comparisons. Reuse sage_presentations.py.
  **After:** cas-dsl T172 and formal constructor/input child [T048](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the selected monic irreducible polynomial quotient presentations retain the structure map, generator class and actual coefficient representation. The two F9 presentations are compared by the specified generator substitution with its inverse; apply both maps to the complete coefficient and generator data.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [023-fields T002](tasks.md), [023-fields T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Checkψφ(a)=a,φψ(b)=b, coefficients fixed, and nonidentity actionφ(a)=b+2≠b. ForQ(i), conjugation sendsi↦-i, fixesQQ and squares toidentity. Reject a generator image not satisfying its actual source polynomial, even if the target has the same order.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v1.py::test_working_action`. Request the selected isomorphism φ:F3[a]/(a²+1)→E with φ(a)=b+2. Retain the actual returned point b+2 and apply the supplied inverse ψ(b)=a+1, obtaining the original generator a. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_023_fields_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.fields@1`, including `cmp.f9.translation`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T049](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/023-fields/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [023-fields T003](tasks.md), [023-fields T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete both named finite presentations, all specified generator/coefficient comparisons and the early rational quadratic/conjugation interface. Do not make this version wait for the full real/complex field domain.

**Mandatory release identity control:** implement `tests/public_contracts/test_023_fields_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_023_fields_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_023_fields_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the independently supplied presentation E=F3[b]/(b²+b+2) as the selected finite field. Retain the actual generator class b and square it, obtaining2b+1 at E, not a generator identified only by field order. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_023_fields_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.fields@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T071.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T071 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** The actual real and complex fields (obj.fields.reals/complexes), with supported exact algebraic points, selected inclusion and algebraic root/embedding data. Reuse exact algebraic arithmetic and actual unit/inverse and comparison interfaces. This is an executable domain inside R and C, not a claim that arbitrary reals/complexes admit finite exact representations or decidable equality. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T083](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.fields@2`. **Formal implementer:** [009-algebraic-category-catalogue T051/T052/T053](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T051](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T052](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T053](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).

**Contract implementer:** [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md). A separate contract worker completes these exact generated layouts and real-frame checks; consume the compatible published revision here. Reuse a previously validated generic form when it already satisfies that complete child acceptance. Do not invent a category-specific SDK or make the leaf worker implement contract code.


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#023-fields-a08). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Fields.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use AA/QQbar exact algebraic points of the actual declared R/C fields, their selected embeddings and exact inverse operations. Distinguish the unqualified square relation/root multiset, the nonnegative real square-root inverse, and any separately authorized branch-selected root carrying branch/embedding choice data; do not substitute a totalized or principal-branch default. The representation does not claim decidable equality for arbitrary real/complex values or absorb the separate analytic domain.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℝ,ℂ as actual field objects; extend selected arithmetic, unit inversion/division and actual field maps to exact algebraic points in their carriers.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [023-fields T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Choose the positive real√2 through the actual public point API andi inC. Require√2²=2,i²=-1 and distinct positive/negative real roots. InC, inverse(1+i)=(1-i)/2; zero rejects unit admission.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v2.py::test_working_constructor`. Request the selected complex field and its actual algebraic point i. Retain i and square it, obtaining the actual rational inclusion−1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.fields@2`, including `obj.fields.reals`, `obj.fields.complexes`, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage AA/QQbar exact algebraic arithmetic and comparison, with selected coefficient maps. They realize the supported algebraic points of the full mathematical fields, not all real/complex numbers. Use the approximation relation of Sets@4 and the corrected radical semantics (nonnegative real square-root inverse, complex square relation/root multiset, any separately authorized branch-selected operation with retained choice data; never a totalized branch default). SymPy's symbolic radicals are useful for analytic forms but are not the chosen exact algebraic equality domain.
  **After:** cas-dsl T172 and formal constructor/input child [T051](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and the published contract forms [T023: Non-integral rational points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), [T024: Exact real and complex points](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: ℝ,ℂ as actual field objects; extend selected arithmetic, unit inversion/division and actual field maps to exact algebraic points in their carriers.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [023-fields T005](tasks.md), [023-fields T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Invoke the real→complex inclusion and its coefficient comparison withQQ. Check conjugation and actual real/imaginary maps on1+i√2, with their declared field/ring domains; distinguish the unqualified square relation/root multiset from any separately selected branch operation carrying its branch/embedding choice and dependent notation (for z=−3 the complex root multiset has simple roots ±i√3). Validate certified approximation bounds against the exact same point rather than decimal strings.

**Single-request working case to implement:** `tests/public_contracts/test_023_fields_v2.py::test_working_action`. Request complex conjugation on the supplied point1+i√2, with √2 selected positively by its existing public root producer. Retain the returned point1−i√2 and apply the actual imaginary-part map, obtaining−√2 at the selected real carrier. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.fields@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T052](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/023-fields/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_023_fields_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_023_fields_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [023-fields T006](tasks.md), [023-fields T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every exact algebraic root/embedding, arithmetic, unit and comparison clause at the supported computational points. Unsupported analytic or arbitrary-real inputs do not inherit these decidability claims.

**Mandatory release identity control:** implement `tests/public_contracts/test_023_fields_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_023_fields_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_023_fields_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the selected complex field and its actual algebraic point i. Retain i and square it, obtaining the actual rational inclusion−1. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_023_fields_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.fields@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T053](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T083.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T083 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
