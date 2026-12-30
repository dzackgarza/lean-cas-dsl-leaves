# Tasks: Schemes category implementation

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

**Domain:** The declared affine Spec constructions of the selected polynomial/commutative ring parents, with actual contravariant morphism action where selected. Use Algebra/Schemes and obj.schemes.spec_base; retain the selected coordinate ring and map. The existing affine scheme typing judgments are formal. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T046](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.schemes@0`. **Formal implementer:** [007-scheme-and-stack-geometry T021/T022/T023](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
Its separate constructor/input task is [T021](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md),
map/action task is [T022](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and full-law release task is
[T023](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a02). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Schemes.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** The Spec action is contravariant on the actual ring map. Reuse the published coordinate-ring action and formal affine interpretation; do not create a separate native scheme representation for a formal placement.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Spec(R)∈Ob(Schemes) for R∈Ob(CommutativeRings); for φ:R⟶_CommRing S, Spec.map(φ):Spec(S)⟶_Schemes Spec(R), the action of the actual contravariant Spec functor. Use formal interpretation for the selected affine placements.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** For f:Q[x]→Q[y], x↦y², construct the selected Spec arrow Spec Q[y]→Spec Q[x] and preserve its exact coordinate map.

**Single-request working case to implement:** `tests/public_contracts/test_036_schemes_v0.py::test_working_constructor`. Construct the affine Spec arrow for the prepared ring map QQ[x]→QQ[y], x↦y², once through the generic public API. Its retained coordinate-map continuation sends x↦y²; no synthetic scheme primitive is introduced. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [022-commutative-rings T001](../022-commutative-rings/tasks.md), [022-commutative-rings T002](../022-commutative-rings/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.schemes@0`, including `obj.schemes.spec_base`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Lean's actual Spec/Γ and coefficient map supply the affine anti-equivalence action. Native coordinate-ring data from Sage suffice; no separate scheme backend call for the four placement assertions. Preserve actual coefficient and coordinate map when passing to Spec.
  **After:** cas-dsl T172 and formal constructor/input child [T021](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Spec(R)∈Ob(Schemes) for R∈Ob(CommutativeRings); for φ:R⟶_CommRing S, Spec.map(φ):Spec(S)⟶_Schemes Spec(R), the action of the actual contravariant Spec functor. Use formal interpretation for the selected affine placements.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [036-schemes T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Compose g:Q[y]→Q[z],y↦z+1: the coordinate composite sends x↦(z+1)² and the scheme composite has reversed endpoints. Evaluate the coordinate map on x and1.

**Single-request working case to implement:** `tests/public_contracts/test_036_schemes_v0.py::test_working_action`. Compose the prepared Spec arrows corresponding to x↦y² and y↦z+1 once. Apply its returned coordinate map to x and require(z+1)² with the actual reversed scheme endpoints. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.schemes@0`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T022](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/036-schemes/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [036-schemes T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete the original affine placements and any required actual coordinate continuations, preserving the ring and morphism rather than a point count or a printed variety.

**Mandatory release identity control:** implement `tests/public_contracts/test_036_schemes_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_036_schemes_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_036_schemes_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the affine Spec arrow for the prepared ring map QQ[x]→QQ[y], x↦y², once through the generic public API. Its retained coordinate-map continuation sends x↦y²; no synthetic scheme primitive is introduced. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.schemes@0`.
  **After:** T001, T002, the exact formal law/release child
  [T023](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T046.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T046 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Finite affine presentations with specified exact coefficient rings, finitely generated ideals, and finitely many localization denominators. Closed/basic open immersions, fibre products, dimension and actual residue maps at supplied primes use the corresponding commutative-ring operations. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T113](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.schemes@1`. **Formal implementer:** [007-scheme-and-stack-geometry T024/T025/T026](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
Its separate constructor/input task is [T024](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md),
map/action task is [T025](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and full-law release task is
[T026](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#036-schemes-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Schemes.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use exact quotient/localization and algebra pushout maps, then the declared contravariant Spec action. Prime-point transport is contraction; a K-valued point is its supplied ring homomorphism, distinct from a prime or categorical point.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For the selected finite-presentation affine subschemes use the defining ideal, closed immersion, principal opens from localization, membership at a specified point, and actual coordinate-ring quotient/localization maps. For the specified characteristic-zero smooth ambient affine equations, compute the singular locus via the actual Jacobian/Fitting ideal construction under its verified dimension/complete-intersection hypotheses; preserve the scheme structure. A Fitting fibre-dimension threshold alone is not a general smoothness criterion: use the stated geometric hypotheses and distinguish the actual differential module, its fibre dimensions and the locally free locus (Core(Mod_R)@2).

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [022-commutative-rings T010](../022-commutative-rings/tasks.md), [022-commutative-rings T011](../022-commutative-rings/tasks.md), [035-algebras T004](../035-algebras/tasks.md), [035-algebras T005](../035-algebras/tasks.md), [036-schemes T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For A=Q[x]/(x²), D(x) is empty with zero localized coordinate ring, while D(1) is the original nonreduced scheme. Preserve the nonzero nilpotent x before localization. For f:Q[t]→Q[x],t↦x², the prime(x) contracts to(t).

**Single-request working case to implement:** `tests/public_contracts/test_036_schemes_v1.py::test_working_constructor`. Request D(x) in Spec(QQ[x]/(x²)) once. Its retained coordinate ring is the zero localization, whose unit equals zero; the nilpotent input belongs to the prepared nonreduced parent. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.schemes@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the existing Sage Extensions affine_spec.py, singularities.py and relative_proj.py as the native geometric implementation, with actual coefficient rings and ideal quotient/localization maps. Sage/Singular polynomial ideals and Sage Extensions selected-presentation module maps supply required Jacobian/ideal calculations on their admitted domains.
  **After:** cas-dsl T172 and formal constructor/input child [T024](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For the selected finite-presentation affine subschemes use the defining ideal, closed immersion, principal opens from localization, membership at a specified point, and actual coordinate-ring quotient/localization maps. For the specified characteristic-zero smooth ambient affine equations, compute the singular locus via the actual Jacobian/Fitting ideal construction under its verified dimension/complete-intersection hypotheses; preserve the scheme structure. A Fitting fibre-dimension threshold alone is not a general smoothness criterion: use the stated geometric hypotheses and distinguish the actual differential module, its fibre dimensions and the locally free locus (Core(Mod_R)@2).

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T011](../022-commutative-rings/tasks.md), [035-algebras T005](../035-algebras/tasks.md), [036-schemes T002](tasks.md), [036-schemes T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Build the nonreduced fibre over t=0 using the actual tensor pushout and both projections. Two distinct compatible algebra maps yield their distinct scheme mediators with reversed orientation. For supplied prime data, check the actual local-ring/stalk factor on numerator and denominator.

**Single-request working case to implement:** `tests/public_contracts/test_036_schemes_v1.py::test_working_action`. For the prepared nonreduced fibre Spec(QQ[x]/(x²)) over t=0, apply the coordinate map of the supplied scheme endomorphism x↦2x once to[x]. Require2[x], still nonzero at the actual quotient. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.schemes@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T025](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/036-schemes/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_036_schemes_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_036_schemes_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [036-schemes T003](tasks.md), [036-schemes T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain every selected closed/open immersion, residue map, dimension, affine fibre and later source-prescribed geometric obligation. No reduced locus, point enumeration or generic rational-point search substitutes for these exact structures.

**Mandatory release identity control:** implement `tests/public_contracts/test_036_schemes_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_036_schemes_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_036_schemes_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request D(x) in Spec(QQ[x]/(x²)) once. Its retained coordinate ring is the zero localization, whose unit equals zero; the nilpotent input belongs to the prepared nonreduced parent. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_036_schemes_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.schemes@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T026](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T113.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T113 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
