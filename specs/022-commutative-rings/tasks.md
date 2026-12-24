# Tasks: Commutative Rings category implementation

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

**Domain:** For each selected R, use its actual ideal inclusion category and the regular-module image construction. The PID property is the full replete refinement of commutative rings with every ideal principal, not a chosen generator section. The selected family of ideal/presentation operations is specified at Ideals(R); ring quotient objects and quotient morphisms retain the actual ideal and ring homomorphism. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T029](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.commutative_rings@0`. **Formal implementer:** [009-algebraic-category-catalogue T033/T034/T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T033](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T034](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CommutativeRings.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the actual scalar ring homomorphisms and native integer localization for nonzero denominators. A factor is evaluated by f(a)f(s)^-1 after actual unit admission; it must not coerce an intermediate rational into a noninjective residue target. Zero denominators use the actual zero quotient.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℤ,ℚ,ZMod(n) as the selected CommRingCat objects; for R∈Ob(CommutativeRings), the initial ring map ℤ⟶_CommRing R. The functors CommutativeRings⥤Rings and CommutativeRings⥤CommutativeMonoids on objects and actual homomorphisms.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Construct Z[1/5] with its original coefficient map and selected inverse of5. The maps toQQ andZ/2 factor; the map toZ/5 does not. Construct Z[1/0] as the zero ring, not an invalid fraction field. Retain the selected ideal/ring quotient maps and the zero ring's actual identities.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v0.py::test_working_constructor`. Request the actual localization ZZ[1/5] with its selected inverse u of5. Retain u and multiply it by the image of5, obtaining the selected unit1 in that localization. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [025-modules-r T012](../025-modules-r/tasks.md), [047-ideals-r T009](../047-ideals-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.commutative_rings@0`, including `obj.commutative_rings.integers`, `obj.commutative_rings.rationals`, `obj.commutative_rings.integers_mod`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Sage ZZ, QQ, Zmod, actual ring.hom and canonical_coerce only after selected formal map established. Ideal quotient via actual parent quotient and induced hom; retain the coefficient map used for restriction of scalars. For nonzero integer denominators use Sage ZZ.localization and the actual coercion from ZZ into the selected parent. Native numerator/denominator and unit checks implement the factor into an admitted target by f(a)f(s)⁻¹.
  **After:** cas-dsl T172 and formal constructor/input child [T033](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: ℤ,ℚ,ZMod(n) as the selected CommRingCat objects; for R∈Ob(CommutativeRings), the initial ring map ℤ⟶_CommRing R. The functors CommutativeRings⥤Rings and CommutativeRings⥤CommutativeMonoids on objects and actual homomorphisms.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T001](tasks.md), [025-modules-r T020](../025-modules-r/tasks.md), [047-ideals-r T008](../047-ideals-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For the Z/2 factor,1/5 maps to1 and2/5 maps to0; its composite with Z→Z[1/5] is the original quotient map. Invoke the QQ factor on the same source and compare its exact rational value. Test unique factors on the ring generators and actual unit inverse, and reject a supplied factor that sends5 to a nonunit.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v0.py::test_working_action`. Request the admitted factor ZZ[1/5]→Z/2 of the integer quotient map and apply it to2/5. Retain the actual target residue0 and add target1, obtaining1; the factor uses the original localization/quotient maps. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.commutative_rings@0`, including `mor.commutative_rings.integer_coefficients`, `fun.commutative_rings.ring`, `fun.commutative_rings.multiplicative_commutative_monoid`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T034](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/022-commutative-rings/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [022-commutative-rings T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete finite-denominator localization, quotients, actual coefficient maps and the specified PID/ideal comparisons at their own domains. The PID property is not replaced by a global chosen-generator section.

**Mandatory release identity control:** implement `tests/public_contracts/test_022_commutative_rings_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_022_commutative_rings_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_022_commutative_rings_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the actual localization ZZ[1/5] with its selected inverse u of5. Retain u and multiply it by the image of5, obtaining the selected unit1 in that localization. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.commutative_rings@0`.
  **After:** T001, T002, the exact formal law/release child
  [T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T029.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T029 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Univariate polynomial algebras over the admitted exact Z/Q and residue coefficients, with actual constants/variable maps and selected changes of coefficients. Polynomials and PolynomialPresentations supply the declarations; their Sets-owned factorization and root maps retain admitted nonzero/monic hypotheses and complete outputs. Square matrix rings are not included as commutative parents. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T044](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.commutative_rings@1`. **Formal implementer:** [009-algebraic-category-catalogue T036/T037/T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T036](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T037](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a10). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CommutativeRings.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): quotient R/I, field quotient for maximal ideals, residue field of prime via localization/quotient and its fraction-field comparison, and fraction field of an integral domain; precise hypothesis/domain and actual maps The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use actual PolynomialRing/quotient parents and hom([generator images],target) with the specified coefficient map. Admission checks the defining polynomial relations, and native factorization retains unit/content/multiplicity. Equal quotient size does not determine a comparison. Use native quotient and localization maps separately; check prime/maximal/domain hypotheses before invoking the field construction. Obtain κ(p) via the selected R_p→R_p/pR_p, and its checked comparison with Frac(R/p); never infer a field from the native parent name.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For p∈U(Polynomial R), AdjoinRoot p∈Ob(CommutativeRings) is R[x]/(p), with quotient homomorphism Polynomial R⟶_CommRing AdjoinRoot p. For c∈U(R), the registered translation isomorphism AdjoinRoot p≅AdjoinRoot(Polynomial.taylor c p) in CommutativeRings, retaining both maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [021-commutative-monoids T007](../021-commutative-monoids/tasks.md), [022-commutative-rings T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Construct Q[x]/(x²+1) with its actual class a and relationa²=-1, together with the selected coefficient inclusion. Construct Z[x] and a residue-coefficient polynomial parent without treating square matrix rings as commutative. On the admitted rational polynomial ring distinguish quotient by (x²+1) with the actual field refinement from a quotient not known maximal.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v1.py::test_working_constructor`. Request QQ[x]/(x²+1) and its actual generator class a. Retain a and square it in that quotient, obtaining the coefficient image−1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.commutative_rings@1`, including `obj.commutative_rings.polynomial_quotient`, `obj.commutative_rings.f9_x`, `obj.commutative_rings.f9_y`, `obj.commutative_rings.rational_dual_x`, `obj.commutative_rings.rational_dual_y`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use PolynomialRing, actual AdjoinRoot/quotient parents (Sage R.quotient(p,'a')), hom([image],target) with compatible coefficient map, actual inverse comparison by the specified generator images, p.factor() and roots. Reuse sage_presentations.py; equal field sizes do not determine the map. For integer polynomials factor unit/content separately via native Factorization. Use native quotient and localization maps separately; check prime/maximal/domain hypotheses before invoking the field construction. Obtain κ(p) via the selected R_p→R_p/pR_p, and its checked comparison with Frac(R/p); never infer a field from the native parent name.
  **After:** cas-dsl T172 and formal constructor/input child [T036](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For p∈U(Polynomial R), AdjoinRoot p∈Ob(CommutativeRings) is R[x]/(p), with quotient homomorphism Polynomial R⟶_CommRing AdjoinRoot p. For c∈U(R), the registered translation isomorphism AdjoinRoot p≅AdjoinRoot(Polynomial.taylor c p) in CommutativeRings, retaining both maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T002](tasks.md), [022-commutative-rings T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Conjugation sendsa↦-a and squares to the identity on both the generator and coefficients. A proposed quotient map sendinga↦1 intoQQ rejects because1²+1≠0. For p=6(x-1)² overZZ retain unit/content6 and multiplicity2, and check coefficient change/evaluation through the actual maps. Apply the actual quotient projection and its descended field comparison; retain both maps when an isomorphism is required.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v1.py::test_working_action`. Request the actual conjugation quotient endomorphism a↦−a. Apply it to the retained generator class a, retain the result−a and apply the same endomorphism again, obtaining the original a. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.commutative_rings@1`, including `cmp.polynomial_quotient.translation`, `cmp.f9.translation`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T037](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/022-commutative-rings/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [022-commutative-rings T003](tasks.md), [022-commutative-rings T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every stated polynomial, root-adjoining, quotient, coefficient and variable map, including both inverse maps of the selected presentations. No invariant-only identification replaces a ring homomorphism. Apply the actual quotient projection and its descended field comparison; retain both maps when an isomorphism is required.

**Mandatory release identity control:** implement `tests/public_contracts/test_022_commutative_rings_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_022_commutative_rings_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_022_commutative_rings_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request QQ[x]/(x²+1) and its actual generator class a. Retain a and square it in that quotient, obtaining the coefficient image−1. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.commutative_rings@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T044.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T044 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** The actual real and complex commutative rings at their supported exact algebraic point domains and their selected polynomial rings, including multivariate polynomial rings with their variable and coefficient maps. Use NamedCommutativeRings' rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T077](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.commutative_rings@2`. **Formal implementer:** [009-algebraic-category-catalogue T039/T040/T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T039](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T040](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a14). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CommutativeRings.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use selected AA/QQbar coefficient maps, actual multivariate parents and the stated exact ideal/dimension algorithms. Formal-series refinements reuse their existing coefficient and quotient maps, not an independent series representation.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: ℝ,ℂ as the actual commutative-ring objects; actual ring morphisms ℚ⟶_CommRing ℝ, ℚ⟶_CommRing ℂ, ℝ⟶_CommRing ℂ.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [022-commutative-rings T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Construct the actual real and complex commutative rings at admitted algebraic points and their multivariate polynomial parent. Distinguish the selected generatorsx,y; for the free polynomial ring overQQ the stated dimension is2, with its actual coefficient map rather than a dimension field on a scalar.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v2.py::test_working_constructor`. Request the admitted commutative polynomial parent QQ[x,y] with distinct selected generators. Retain the actual polynomial x²+y and evaluate it at x=0,y=1, obtaining the coefficient point1. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.commutative_rings@2`, including `obj.commutative_rings.reals`, `obj.commutative_rings.complexes`, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use actual Sage multivariate parent and coefficient maps, native total_degree, Krull dimension from the formal polynomial-ring formula for the specified free algebra or the actual ideal dimension computation for later quotients. Reuse exact algebraic coefficient and lazy-series routines. Reuse the selected Sage/Singular ideal operations (Ideals@1) for deeper polynomial ideals; the alternative Oscar realization is compared there.
  **After:** cas-dsl T172 and formal constructor/input child [T039](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: ℝ,ℂ as the actual commutative-ring objects; actual ring morphisms ℚ⟶_CommRing ℝ, ℚ⟶_CommRing ℂ, ℝ⟶_CommRing ℂ.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T005](tasks.md), [022-commutative-rings T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Apply rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients to3/2 and the selected √2; verify their declared comparison squares. For p=x²+y over an admitted coefficient parent, the map x↦u+1,y↦v gives(u+1)²+v at the actual target. Retain the corresponding formal-series coefficient-change maps where specified.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v2.py::test_working_action`. Request the actual rational_real_coefficients map and apply it to3/2. Retain that returned exact real point and multiply it by the real inclusion2, obtaining the real inclusion3; the broader real/complex and polynomial substitution matrix remains intact. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.commutative_rings@2`, including `mor.commutative_rings.rational_real_coefficients`, `mor.commutative_rings.rational_complex_coefficients`, `mor.commutative_rings.real_complex_coefficients`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T040](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/022-commutative-rings/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [022-commutative-rings T006](tasks.md), [022-commutative-rings T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete the full exact algebraic, multivariate, ideal and series clauses at their original per-port domains. Native coercion or equality of symbolic displays is not the selected ring-map authority.

**Mandatory release identity control:** implement `tests/public_contracts/test_022_commutative_rings_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_022_commutative_rings_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_022_commutative_rings_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the admitted commutative polynomial parent QQ[x,y] with distinct selected generators. Retain the actual polynomial x²+y and evaluate it at x=0,y=1, obtaining the coefficient point1. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_022_commutative_rings_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.commutative_rings@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T077.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T077 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 3

**Domain:** The #7 and #9 dependencies extend the @0 universal construction to the selected polynomial and quotient domains, and the supplied primes and local maps. For a finitely presented ring R and one denominator a, R[t]/(at−1) realizes R[1/a] with its original map, also when a is a zero divisor. For any f:R→B with f(a) a unit, the unique factor sends t to its inverse. The complete [Version 3](spec.md#version-3) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T116](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.commutative_rings@3`. **Formal implementer:** [009-algebraic-category-catalogue T042/T043/T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T042](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T043](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a09), [A10](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a10), [A11](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a11), [A12](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a12), [A13](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a13), [A14](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a14), [A15](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#022-commutative-rings-a15). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CommutativeRings.V3`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): quotient R/I, field quotient for maximal ideals, residue field of prime via localization/quotient and its fraction-field comparison, and fraction field of an integral domain; precise hypothesis/domain and actual maps The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use the existing Sage/Singular finite quotient presentation with added inverse-generator relations for zero-divisor localizations, and the actual Oscar bridge for the specified prime/local domains. Do not call the domain-only Localization API on a non-domain or replace a local ring by its fraction field. Public map admission uses the actual contracted prime/unit condition. Use native quotient and localization maps separately; check prime/maximal/domain hypotheses before invoking the field construction. Obtain κ(p) via the selected R_p→R_p/pR_p, and its checked comparison with Frac(R/p); never infer a field from the native parent name.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-3). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 10: T010

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v3.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For an admitted multiplicative subset S, retain R→S⁻¹R, the units of the images of S and its universal factorization. For a selected domain use its actual fraction field with the structure map, not equality of coordinate rings. Extend @0 to finite principal-open presentations of polynomial rings **and their quotients** over the admitted exact coefficient fields, including zero divisors and nilpotents, and the specified prime localizations and stalk maps. For f:R→T and multiplicative systems S,V with f(S) mapping into units of V⁻¹T, the induced arrow S⁻¹R→V⁻¹T is the factor of i_V∘f. For a supplied prime q of T, use p=f⁻¹(q) and the actual map R_p→T_q. Preserve both localization arrows; p-adic completion is distinct.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [022-commutative-rings T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For R=Q[x]/(x²-x), localize atx by adjoiningt withxt=1: the resulting ring hasx=1 and retains1≠0. ForQ[e]/(e²), localization ate is the zero ring. For the selected localizationQ[x]_(x), x is a nonzero nonunit whereas1+x is a unit; a fraction-field substitution fails this control. On k[x,y] with p=(x), use quotient k[y] and residue field k(y), retaining actual maps and rejecting y as a unit in k[y].

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v3.py::test_working_constructor`. Request the localization of R=QQ[x]/(x²−x) at its actual class x, using the selected inverse generator t with xt=1. Retain the returned ring and the image of x; that image equals its actual unit1 and the unit is distinct from0. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v3.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T010 Bind the native constructors and primitive computations for
  `cat.commutative_rings@3`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 3 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Reuse @0 integer localization and fraction-field maps. For integral-domain polynomial parents Sage Localization is suitable when exact divisibility is available. For finite presented quotients, do not use that domain-only API: use the native quotient by the original relations and the additional inverse-generator relations with the selected polynomial and quotient maps. Use native quotient and localization maps separately; check prime/maximal/domain hypotheses before invoking the field construction. Obtain κ(p) via the selected R_p→R_p/pR_p, and its checked comparison with Frac(R/p); never infer a field from the native parent name.
  **After:** cas-dsl T172 and formal constructor/input child [T042](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 11: T011

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v3.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For an admitted multiplicative subset S, retain R→S⁻¹R, the units of the images of S and its universal factorization. For a selected domain use its actual fraction field with the structure map, not equality of coordinate rings. Extend @0 to finite principal-open presentations of polynomial rings **and their quotients** over the admitted exact coefficient fields, including zero divisors and nilpotents, and the specified prime localizations and stalk maps. For f:R→T and multiplicative systems S,V with f(S) mapping into units of V⁻¹T, the induced arrow S⁻¹R→V⁻¹T is the factor of i_V∘f. For a supplied prime q of T, use p=f⁻¹(q) and the actual map R_p→T_q. Preserve both localization arrows; p-adic completion is distinct.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T008](tasks.md), [022-commutative-rings T010](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** The evaluationx↦1 factors through the first localization and sends the inverse generator to1; evaluationx↦0 does not. Invoke both original and induced coefficient maps, and the selected prime-local factor after checking contraction. For quotient-localized input, use the actual presenting polynomial projection in the factor and verify it kills the defining ideal. Return residue/stalk maps at their exact endpoints. Continue through the selected localization and residue map: y is invertible in k(y); compare both directions with Frac(k[y]) using the actual maps. Keep the original polynomial prime/localization controls.

**Single-request working case to implement:** `tests/public_contracts/test_022_commutative_rings_v3.py::test_working_action`. Request the admitted factor of evaluation x↦1 through that same localization. Apply it to the actual inverse generator t, retain the QQ result1 and multiply by1, obtaining1; do not replace the presenting quotient/projection. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v3.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T011 Connect the arrow actions and public continuations for
  `cat.commutative_rings@3`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 3](spec.md#version-3) requires
  them. **After:** T010 and formal map/action child [T043](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 12: T012

Paths: leaves.json, README.md, specs/022-commutative-rings/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_022_commutative_rings_v3.py

**Exact semantic case to implement:** `tests/public_contracts/test_022_commutative_rings_v3.py::test_version_contract`.

Run the complete public contract for this exact Version 3: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [022-commutative-rings T009](tasks.md), [022-commutative-rings T011](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete all source-required finite-presentation, prime/local and specified completion-observation domains. Finite-precision p-adic observations do not establish arbitrary exact p-adic equality, and native map constructors with unchecked unit conditions need the stated public admission first. Continue through the selected localization and residue map: y is invertible in k(y); compare both directions with Frac(k[y]) using the actual maps. Keep the original polynomial prime/localization controls.

**Mandatory release identity control:** implement `tests/public_contracts/test_022_commutative_rings_v3.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_022_commutative_rings_v3.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_022_commutative_rings_v3.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the localization of R=QQ[x]/(x²−x) at its actual class x, using the selected inverse generator t with xt=1. Retain the returned ring and the image of x; that image equals its actual unit1 and the unit is distinct from0. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_022_commutative_rings_v3.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T012 Publish and integrate the complete `cat.commutative_rings@3`.
  **After:** T010, T011 and the complete previous-version release T009, the exact formal law/release child
  [T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T116.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 3 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T116 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
