# Tasks: Algebras category implementation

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

**Domain:** The actual selected commutative base ring and structure map R -> A, initially the polynomial and multivariate polynomial algebras over Q and C required by the source, and the registered scalar-extension examples. Use obj.algebras.polynomials/mv_polynomials/scalar_extension and fun.algebras.forget in Algebra/Algebras, and the named coefficient-map algebras in NamedCommutativeRings. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T045](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.algebras@0`. **Formal implementer:** [009-algebraic-category-catalogue T108/T109/T110](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T108](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T109](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T110](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Algebras.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the actual selected coefficient homomorphism and polynomial parent. A native generator-image hom must preserve that base map; forgetting the Under object returns its actual carrier and map. Free extensions are determined by generator images and the coefficient equation on the full admitted polynomial domain.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For R,A∈Ob(CommutativeRings), φ:R⟶_CommRing A gives Under.mk φ∈Ob(Algebras(R)) (the under category of R). Polynomial and multivariate polynomial algebras are Under.mk of the actual coefficient maps R⟶Polynomial R and R⟶MvPolynomial(S,R), for every set S of variables; S=Fin n is the registered instance whose elements have a finite native representation without further data.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** Construct Q[x,y] as a Q-algebra and C[x] at the actual declared exact complex parent, with their public coefficient and variable maps. For Q[x,y]→Q[z], send x↦z+1,y↦z² and verify (x*y+2)↦z³+z²+2.

**Single-request working case to implement:** `tests/public_contracts/test_035_algebras_v0.py::test_working_constructor`. Construct the selected QQ-algebra QQ[x,y] once. Use its returned public variable/coefficient continuation to retain the point xy+2 at the actual selected algebra, with the given QQ structure map. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [022-commutative-rings T001](../022-commutative-rings/tasks.md), [022-commutative-rings T002](../022-commutative-rings/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.algebras@0`, including `obj.algebras.scalar_extension`, `obj.algebras.polynomials`, `obj.algebras.mv_polynomials`, `obj.algebras.real_integer`, `obj.algebras.real_rational`, `obj.algebras.complex_integer`, `obj.algebras.complex_rational`, `obj.algebras.complex_real`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the existing native polynomial ring parent and its coefficient hom; the Under-category placement and induced map are formal. A map out of a polynomial algebra is the native R.hom(generator images,target,base_map=...) at the actual coefficients (use the specific parent signature), not an independent arithmetic engine. Reuse sage_presentations.py.
  **After:** cas-dsl T172 and formal constructor/input child [T108](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For A=(φ:R⟶A₀), B=(ψ:R⟶B₀), a map A⟶_Algebras(R)B is f:A₀⟶_CommRing B₀ with f∘φ=ψ. Forget:Algebras(R)⥤CommutativeRings sends A↦A₀ and the map to f. The structure map is the actual φ.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [035-algebras T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Compose with z↦2w and obtain8w³+4w²+2. For the polynomial coproduct, check both variable inclusions and the unique map extending the supplied two families. A proposed coefficient-changing map that does not fix the selected Q base rejects.

**Single-request working case to implement:** `tests/public_contracts/test_035_algebras_v0.py::test_working_action`. Apply the prepared algebra homomorphism x↦z+1,y↦z² once to xy+2. Require z³+z²+2 in the actual QQ[z] target; the further composition and coproduct remain full-milestone checks. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.algebras@0`, including `fun.algebras.forget`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T109](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/035-algebras/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [035-algebras T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain every named real/complex scalar algebra and original finite polynomial free-algebra continuation, with exact parents and structure arrows. A formal placement requires no synthetic native port; any actual public primitive still has the stated argument/result correspondence.

**Mandatory release identity control:** implement `tests/public_contracts/test_035_algebras_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_035_algebras_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_035_algebras_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the selected QQ-algebra QQ[x,y] once. Use its returned public variable/coefficient continuation to retain the point xy+2 at the actual selected algebra, with the given QQ structure map. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.algebras@0`.
  **After:** T001, T002, the exact formal law/release child
  [T110](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T045.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T045 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** For arbitrary selected commutative R-algebra structure maps R→A and R→B on the admitted finite polynomial presentations, the pushout has both actual maps and their equality on R. For supplied maps to C agreeing on R, return the unique algebra map from the pushout; for unequal restrictions reject before descent. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T112](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.algebras@1`. **Formal implementer:** [009-algebraic-category-catalogue T111/T112/T113](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
Its separate constructor/input task is [T111](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md),
map/action task is [T112](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and full-law release task is
[T113](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#035-algebras-a09). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.Algebras.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use Sage/Singular presented-algebra pushout and quotient maps over the actual base, with relation coefficients transported by the supplied base morphism. Compute Ω_{A/R} through the actual conormal sequence I/I²→Ω_{P/R}⊗_P A→Ω_{A/R}→0; for a chosen generating family of I use the actual conormal map and chosen-basis Jacobian presentation with its module cokernel, not identification of the generating family or presentation matrix with the intrinsic conormal morphism. Radicalization or fraction-field coercion changes the operation.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Quotient by an ideal gives a presented R-algebra with actual coefficient/variable maps and projection; maps out correspond to variable images killing its defining relations. Compute these maps and compare two actual presentations when a selected iso is supplied.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [022-commutative-rings T004](../022-commutative-rings/tasks.md), [022-commutative-rings T005](../022-commutative-rings/tasks.md), [025-modules-r T007](../025-modules-r/tasks.md), [025-modules-r T008](../025-modules-r/tasks.md), [035-algebras T001](tasks.md), [047-ideals-r T004](../047-ideals-r/tasks.md), [047-ideals-r T005](../047-ideals-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Let R=Q[t], A=Q[x] with t↦x² and S=Q with t↦0. The actual pushout is Q[x]/(x²), whose class x is nonzero with square0. Replacing t↦x yields Q[x]/(x), a different fibre.

**Single-request working case to implement:** `tests/public_contracts/test_035_algebras_v1.py::test_working_constructor`. Request the pushout of QQ[t]→QQ[x], t↦x², and QQ[t]→QQ, t↦0, once. Its retained class[x] is nonzero with square0 in the actual QQ[x]/(x²). Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.algebras@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native Sage/Singular polynomial ideal/quotient construction and homs, actual tensor pushout via the two coefficient/presentation maps and relation ideal. For Ω_{A/R} use the conormal sequence I/I²→Ω_{P/R}⊗_P A→Ω_{A/R}→0 with its actual conormal map/cokernel and universal derivation; compute the Jacobian matrix only as the coordinate presentation after choosing a generating family of I and bases of A^{(J)}, Ω_{P/R}⊗_P A, retaining the comparison to the intrinsic conormal object. Reuse Sage Extensions algebra_modules.py and schemes/base_change.py where selected.
  **After:** cas-dsl T172 and formal constructor/input child [T111](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For A,B over R, their coproduct is A⊗_R B as a commutative algebra, with both algebra maps and descent of pairs of R-algebra maps. For q:R→S, restriction views an S-algebra as R-algebra via q, and extension sends A to S⊗_R A with actual unit and adjunction transposes. For affine geometry these are the ordinary coordinate-ring operations; the derived pushout uses the actual derived algebra model where requested.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [022-commutative-rings T005](../022-commutative-rings/tasks.md), [025-modules-r T008](../025-modules-r/tasks.md), [035-algebras T002](tasks.md), [035-algebras T004](tasks.md), [047-ideals-r T005](../047-ideals-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For B=Q[y] with t↦y², the relative tensor is Q[x,y]/(x²-y²). Maps x↦z,y↦z and x↦z,y↦-z to Q[z] give distinct descents agreeing on R. Unequal base restrictions reject. On Q[x]/(x²), Omega is generated by dx with relation2x dx=0; verify d(x)=dx and d(x²)=0.

**Single-request working case to implement:** `tests/public_contracts/test_035_algebras_v1.py::test_working_action`. Request the descent from QQ[x,y]/(x²−y²) to QQ[z] for x↦z,y↦−z once. Apply the returned map to[x+y] and require0; no second descent or differential calculation belongs to this focus. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.algebras@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T112](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/035-algebras/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_035_algebras_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_035_algebras_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [035-algebras T003](tasks.md), [035-algebras T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Keep the full selected exact-field/integer finite-presentation, norm/trace, dimension, base-change and Kähler domain and its real producer inputs. In characteristic2 the relation differential2x dx vanishes; do not import a characteristic0 simplification.

**Mandatory release identity control:** implement `tests/public_contracts/test_035_algebras_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_035_algebras_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_035_algebras_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the pushout of QQ[t]→QQ[x], t↦x², and QQ[t]→QQ, t↦0, once. Its retained class[x] is nonzero with square0 in the actual QQ[x]/(x²). It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_presentations.py tests/public_contracts/test_035_algebras_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.algebras@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T113](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T112.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T112 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
