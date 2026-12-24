# Tasks: Quotients of fixed-ring modules category interface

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

**Domain:** Modules/Operations: quotient category; fun.arrows_modules.cokernel, fun.arrows_modules.coimage, fun.quotients_modules.projection and codomain. Start with finite-dimensional rational modules and the named integer residue quotients ℤ↠ℤ/n, including n=1, with the actual rank-one cover and its mediator for a supplied generator (see CyclicModules@0); co-develop with module arrows/subobjects. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T064](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.quotients_modules_r@0`. **Formal implementer:** [009-algebraic-category-catalogue T132/T133/T134](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T132](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T133](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T134](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.QuotientsModulesR.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): quotient-point equality, relation-submodule membership on the source, point admission and separately requested subset membership and representative lift fibre; no untyped quotient-membership primitive The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use the actual selected relation submodule and native quotient projection. Descent is defined by the relation-killing equation and must retain its exact source/codomain, not a reconstructed isomorphic quotient. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For p:M↠Q an actual epi in Mod_R, the quotient object is (p,Epi p)∈Ob(Quotients(Mod_R)), the full subcategory of Arr(Mod_R) on epis. Projection:Quotients(Mod_R)⥤Arr(Mod_R) and Codomain:Quotients(Mod_R)⥤Mod_R send p to its actual arrow and Q; maps to the actual square and its codomain component.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** For Q²/Qe1, the projection is pi2 in the selected comparison. The map(a,b)↦2b descends to multiplication by2; (a,b)↦a does not. Include the zero quotient and the integer quotient Z→Z/n for n=1 and n=4. For ℤ→ℤ/4 on the admitted cyclic quotient domain compare q(1)=q(5), q(1)≠q(2), and membership of 4 versus 1 in the relation submodule; keep the distinct source and target points.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_constructor`. Request the quotient QQ²/QQe₁ once. Its retained projection sends e₂ to the selected nonzero quotient generator. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [025-modules-r T021](../025-modules-r/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.quotients_modules_r@0`, including `meth.quotient_projection`, `meth.quotient_codomain`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native Sage finite vector subspace quotient and actual projection, with source and relation submodule. A descendant sends class of v to class of f(v) when actual relation maps admit it. Native linear solve selects representative with actual fibre; no need to choose an unrelated complement. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.
  **After:** cas-dsl T172 and formal constructor/input child [T132](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For p:M↠Q an actual epi in Mod_R, the quotient object is (p,Epi p)∈Ob(Quotients(Mod_R)), the full subcategory of Arr(Mod_R) on epis. Projection:Quotients(Mod_R)⥤Arr(Mod_R) and Codomain:Quotients(Mod_R)⥤Mod_R send p to its actual arrow and Q; maps to the actual square and its codomain component.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T020](../025-modules-r/tasks.md), [048-quotients-modules-r T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For Z/4, send its generator to2 in Z/8: the relation4*2=0 makes a valid induced map. Sending it to1 in Z/8 rejects. Apply the returned map and compare with the original cover equation. Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_action`. Request the induced map ZZ/4→ZZ/8 determined by[1]↦[2] once. Apply that returned map to[3] and require[6] at the exact target. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.quotients_modules_r@0`, including `fun.quotients_modules.projection`, `fun.quotients_modules.codomain`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T133](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/048-quotients-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [048-quotients-modules-r T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete all finite-dimensional rational and named residue quotient, mediator, coimage and cyclic-module continuations with actual rank-one cover and selected representatives. Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Mandatory release identity control:** implement `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the quotient QQ²/QQe₁ once. Its retained projection sends e₂ to the selected nonzero quotient generator. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.quotients_modules_r@0`.
  **After:** T001, T002, the exact formal law/release child
  [T134](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T064.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T064 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** All selected finitely presented integral modules, including mixed free/torsion quotients and invariant/coinvariant projections, actual relation data, representatives and selected free sections of torsion-free quotients. Use actual quotient and descent, not a reconstructed finite group or arbitrary splitting. Retain the selected polynomial module quotient when its ℚ-linear maps are admitted. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T089](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.quotients_modules_r@1`. **Formal implementer:** [009-algebraic-category-catalogue T135/T136/T137](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T135](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T136](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T137](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a08). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.QuotientsModulesR.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): quotient-point equality, relation-submodule membership on the source, point admission and separately requested subset membership and representative lift fibre; no untyped quotient-membership primitive The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use actual presented integer quotient maps and exact Smith transformations. A chosen section is required only where supplied or justified; torsion does not admit an arbitrary free splitting. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend quotient objects, projections/codomain actions and mediators to exact finite integral presentations and the selected ℚ-linear polynomial module, retaining actual relation and quotient map.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T004](../025-modules-r/tasks.md), [025-modules-r T005](../025-modules-r/tasks.md), [048-quotients-modules-r T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For M=Z²/<(4,4)>, use comparison[a,b]↦(a-b,[b]_4), inverse(k,[t])↦[k+t,t]. Both are well-defined and inverse by the relation. The map[a,b]↦[2a+b]_6 is admitted; generator images(2,2) reject since16 is nonzero mod6. For ℤ→ℤ/4 on the admitted cyclic quotient domain compare q(1)=q(5), q(1)≠q(2), and membership of 4 versus 1 in the relation submodule; keep the distinct source and target points.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_constructor`. Request the quotient ZZ²/⟨(4,4)⟩ once. Its retained comparison sends[1,1] to(0,[1]₄), a nonzero order-four point. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.quotients_modules_r@1`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use Sage FGP_Module actual V/W and lift, and Sage Extensions cokernel_projection()/cokernel_morphism() for selected presentations. For the later exact polynomial-coefficient presentations use the existing Sage Extensions quotient and relation maps (Modules@2), not another subquotient representation. Compute two directions of the comparison using actual relations, not only invariant factors. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.
  **After:** cas-dsl T172 and formal constructor/input child [T135](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend quotient objects, projections/codomain actions and mediators to exact finite integral presentations and the selected ℚ-linear polynomial module, retaining actual relation and quotient map.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T005](../025-modules-r/tasks.md), [048-quotients-modules-r T002](tasks.md), [048-quotients-modules-r T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Its kernel is Z⊕Z/2 via(s,[c])↦[3s+2c,2c], image all Z/6. The actual coimage comparison sends class[a,b]↦[2a+b]_6, inverse[1]↦class[0,1]. For diag(2,0):Z²→Z², (1,0) has no lift and all lifts of(2,0) are(1,t). Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_action`. Request the admitted descent [a,b]↦[2a+b]₆ once. Apply the returned map at[1,1] and require[3]₆, using the actual source relation. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.quotients_modules_r@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T136](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/048-quotients-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [048-quotients-modules-r T003](tasks.md), [048-quotients-modules-r T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain full mixed free/torsion, invariant/coinvariant, torsion-free quotient and supplied splitting scope. No rational half may enter integral admission, and finite group invariants alone do not satisfy the map equations. Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Mandatory release identity control:** implement `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the quotient ZZ²/⟨(4,4)⟩ once. Its retained comparison sends[1,1] to(0,[1]₄), a nonzero order-four point. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.quotients_modules_r@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T137](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T089.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T089 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 2

**Domain:** Extend the ordinary quotient, relation and induced-map calculus to the admitted polynomial-coefficient presentations and later #7–#9 continuations. The mixed integral module and its ordinary torsion-free quotient, chosen splitting and coinvariant projection are already @1. The specified derived observations use their actual complexes. The complete [Version 2](spec.md#version-2) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T125](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md),
`cat.quotients_modules_r@2`. **Formal implementer:** [009-algebraic-category-catalogue T138/T139/T140](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
Its separate constructor/input task is [T138](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md),
map/action task is [T139](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and full-law release task is
[T140](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a07), [A08](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a08), [A09](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#048-quotients-modules-r-a09). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.QuotientsModulesR.V2`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner. Each linked formal value/action/law child publishes its corrected part at the existing corresponding native-unit prerequisite (not a new wait for every formal child before the constructor task): quotient-point equality, relation-submodule membership on the source, point admission and separately requested subset membership and representative lift fibre; no untyped quotient-membership primitive The generated contract consumes that publication; do not implement an incompatible old declaration or create another registry.

**Selected native algorithm and complete binding correspondence:** Use the selected exact polynomial-presentation quotient/descent algorithms and actual chain maps for derived observations. Preserve scalar parents and relation modules. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-2). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Extend all ordinary quotient and induced map/representative-fibre operations to the admitted exact polynomial coefficient presentations of Modules@2. For the selected later homological consumers preserve the actual quotient of cycles by boundaries and the induced maps.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [025-modules-r T007](../025-modules-r/tasks.md), [025-modules-r T008](../025-modules-r/tasks.md), [048-quotients-modules-r T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For R=Q[x], M=R/(x²), relation submodule xM gives quotientR/(x). Multiplication by x descends to zero; multiplication by1+x descends to identity although it was nonidentity on M. For ℤ→ℤ/4 on the admitted cyclic quotient domain compare q(1)=q(5), q(1)≠q(2), and membership of 4 versus 1 in the relation submodule; keep the distinct source and target points.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_constructor`. Request (QQ[x]/(x²))/x(QQ[x]/(x²)) once. Its retained projection sends[1] to1 in the actual QQ[x]/(x) quotient. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T007 Bind the native constructors and primitive computations for
  `cat.quotients_modules_r@2`, including the object constructors, required operations and selected results in the version-tagged API, on each port's complete declared
  Version 2 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the existing Sage Extensions exact polynomial-presentation quotient and induced-map operations described in Modules@2, including the actual relation maps and lift/descent. The later homology quotient uses actual kernel and image inclusion in the selected complex and its native quotient map. For q(m),q(m′) compare m−m′ by actual relation membership. For a chosen representative use the actual fibre of q over the specified target point and verify q(m)=y; preserve maps, not raw representatives.
  **After:** cas-dsl T172 and formal constructor/input child [T138](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: Extend all ordinary quotient and induced map/representative-fibre operations to the admitted exact polynomial coefficient presentations of Modules@2. For the selected later homological consumers preserve the actual quotient of cycles by boundaries and the induced maps.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [025-modules-r T008](../025-modules-r/tasks.md), [048-quotients-modules-r T005](tasks.md), [048-quotients-modules-r T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Check the actual projection equations and representatives, and reject a proposed descendant that does not kill the specified relation. For a selected complex, form homology from its actual kernel/image inclusion and quotient projection. Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Single-request working case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_action`. Request the descent of multiplication by1+x through that prepared quotient once. Apply the returned map at the class of1 and require1; the original ambient map remains nonidentity. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T008 Connect the arrow actions and public continuations for
  `cat.quotients_modules_r@2`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 2](spec.md#version-2) requires
  them. **After:** T007 and formal map/action child [T139](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 9: T009

Paths: leaves.json, README.md, specs/048-quotients-modules-r/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_048_quotients_modules_r_v2.py

**Exact semantic case to implement:** `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_version_contract`.

Run the complete public contract for this exact Version 2: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [048-quotients-modules-r T006](tasks.md), [048-quotients-modules-r T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain all original affine/polynomial and later module/derived continuations; ordinary mixed-integral splitting remains the earlier complete domain and is not delayed behind this version. Lift q(1) by the selected fibre operation and check the projection equation; neither a canonical lift nor an unspecified quotient-membership predicate follows from equality.

**Mandatory release identity control:** implement `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request (QQ[x]/(x²))/x(QQ[x]/(x²)) once. Its retained projection sends[1] to1 in the actual QQ[x]/(x) quotient. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_modules.py tests/public_contracts/test_048_quotients_modules_r_v2.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T009 Publish and integrate the complete `cat.quotients_modules_r@2`.
  **After:** T007, T008 and the complete previous-version release T006, the exact formal law/release child
  [T140](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T125.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 2 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T125 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.
