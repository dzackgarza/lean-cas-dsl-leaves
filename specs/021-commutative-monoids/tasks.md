# Tasks: Commutative Monoids category implementation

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

**Domain:** Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T028](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.commutative_monoids@0`. **Formal implementer:** [005-catalogue-foundation-and-release T090/T091/T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T090](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T091](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a05), [A06](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a06), [A07](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#021-commutative-monoids-a07). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.CommutativeMonoids.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use multiplication/one/prod in the selected commutative parent and the source's actual free commutative object representation. Preserve finite index multiplicity and normalized divisibility separately from generated-ideal principality. Gcd is the divisibility-order meet (gcd-monoid meaning), not a Euclidean algorithm or normalized value: a UFD/Euclidean/PID algorithm such as p.gcd realizes it only on its admitted domain, normalization selects a representative after the meet, and the ideal-generator comparison holds only on the appropriate Bézout/principal-ideal domain (over ℤ[x], gcd(2,x)=1 while (2,x) is proper with quotient 𝔽₂). General matrix multiplication is not commutative.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_021_commutative_monoids_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_021_commutative_monoids_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: Use the selected commutative multiplication for finite products with empty unit.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [021-commutative-monoids T006](tasks.md), [021-commutative-monoids T009](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** For QQ values2,2,3 the finite product is12, not6; the empty product is1. The free commutative object on{a,b} retains the exponent family2a+b and has one unit on the empty generator index. A noncommuting matrix-unit pair does not admit the commutative refinement.

**Single-request working case to implement:** `tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_constructor`. Request the selected commutative-monoid structure on QQ and the finite product of the labelled values2,2,3. Retain the actual result12 and multiply by the selected unit1, obtaining12; the repeated factor remains present. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.commutative_monoids@0`, including `op.monoids.mul`, `op.monoids.one`, `bind.sets.finite_product`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use native multiplication/prod and unit in selected commutative parent; for principal ideals use the actual Ideal(ℤ) construction with native normalization (Ideals@0). Where polynomial divisibility gcd is needed, use p.gcd(q) on its declared UFD/exact domain as a realization of the divisibility-order meet, not the definition and not an arbitrary identification of the generated ideal with a principal ideal; normalization is the selected representative and ideal-generator comparison holds only on the Bézout domain (gcd(2,x)=1 in ℤ[x] while (2,x) is proper). The finite commutative fold is distinct from a binary variadic convention.
  **After:** cas-dsl T172 and formal constructor/input child [T090](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_021_commutative_monoids_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_021_commutative_monoids_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: For a commutative monoid structure on a selected M, the corresponding actual CommutativeMonoids object and its functor to Monoids on objects and arrows.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [021-commutative-monoids T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** Permuting the finite index family preserves12. The selected map to a compatible residue parent preserves the admitted product and unit; no denominator-nonunit coercion is permitted. Evaluate the free exponent family at a=2,b=3 and obtain12; check generator relabelling and universal factor equations. Where normalized gcd is admitted, invoke the actual divisibility maps and retain unit normalization.

**Single-request working case to implement:** `tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_action`. Request the free-commutative-monoid generator relabelling a↦c,b↦d and apply it to the actual exponent family2a+b. Retain the returned point2c+d and evaluate it at c=2,d=3, obtaining12. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Connect the arrow actions and public continuations for
  `cat.commutative_monoids@0`, including `fun.commutative_monoids.monoid`, `mor.sets.monoid_power`, `mor.sets.finite_product`. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T091](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/021-commutative-monoids/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_021_commutative_monoids_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_021_commutative_monoids_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [021-commutative-monoids T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete all scalar/polynomial/field domains as their actual producers become available, the free-object maps and unordered finite fold. Do not replace the stated divisibility/gcd meaning by an ideal generator claim.

**Mandatory release identity control:** implement `tests/public_contracts/test_021_commutative_monoids_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_021_commutative_monoids_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the selected commutative-monoid structure on QQ and the finite product of the labelled values2,2,3. Retain the actual result12 and multiply by the selected unit1, obtaining12; the repeated factor remains present. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_021_commutative_monoids_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.commutative_monoids@0`.
  **After:** T001, T002, the exact formal law/release child
  [T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T028.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T028 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Narrow public interface: selected-folds

**Complete receiving scope:** Finite ordered folds, commutative folds and powers. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** Actual lawful finite tables and the admitted selected scalar/vector monoid structures. Ordered lists use monoids/additive monoids; unordered finite-set and occurrence-indexed multiset folds require the declared commutative refinement. Empty inputs are included. Gcd, polynomial, ideal and free-object completion are not prerequisites.

**Exact mathematical source:** [005-catalogue-foundation-and-release T198/T199/T200](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-folds). The public
families include `mor.sets.finite_sum`, `mor.sets.finite_product`, `bind.sets.finite_sum`, `bind.sets.finite_product`, `mor.sets.monoid_power`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_folds.py

**Complete unit case to implement:** `tests/public_contracts/test_selected_folds.py::test_fold_input_admission`.

Admit the finite endomorphism monoid End(Fin2) with actual composition, swap t and constant map c0: evaluating (t∘c0)(0) gives1 whereas (c0∘t)(0) gives0. Use this as the ordered-fold control, and reject its use as an unordered commutative fold. Also admit a commutative finite additive table with zero and test the empty input. Reject a supplied table or identity that violates the required equations.

**Single-request working case to implement:** `tests/public_contracts/test_selected_folds.py::test_working_constructor`. Construct the lawful finite-table monoid End(Fin2) once from its four actual functions, composition table and identity function. Its retained multiplication on t=swap and c0=constant0 yields a function sending0 to1 under a*b=a∘b; no free-monoid release is required. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The complete fixed controls above and every linked constructor/action clause remain mandatory at this unit's full milestone. The working selector performs only its separate single request and dependent continuation.

- [ ] T004 Consume formal005 T198’s actual public finite-table constructor/admission: a selected finite carrier, operation map and identity satisfying the complete associative and two-sided-unit equations, with the additive analogue. Preserve its exact forgetting/operation/identity projections and supplied homomorphism. Bind the already selected native operations and finite input/occurrence representations. A bare set or an operation with no identity does not acquire a monoid structure.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core), [005-catalogue-foundation-and-release T198](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), [contract001 T029/T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_fold_input_admission` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_folds.py

**Complete unit case to implement:** `tests/public_contracts/test_selected_folds.py::test_ordered_commutative_fold_laws`.

Check fold(l++k)=fold(l)*fold(k), power(a,0)=1 and power(a,n+1)=power(a,n)*a through actual public values, including empty and noncommutative cases. A supplied structure hom must commute with the fold. For the commutative domain, bijectively reindex a finite family and preserve the result; repeat one occurrence and verify multiplicity is retained. A finite-subset binder must evaluate at its actual ambient and input subset, with empty sum/product0/1.

**Single-request working case to implement:** `tests/public_contracts/test_selected_folds.py::test_working_action`. With the prepared End(Fin2) monoid, t the swap and c0 constant0, invoke its ordered fold on[t,c0] once under multiplication a*b=a∘b. The returned function applied to0 is1; this is not the reversed order. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_working_action`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The complete fixed controls above and every linked constructor/action clause remain mandatory at this unit's full milestone. The working selector performs only its separate single request and dependent continuation.

**Actual public input prerequisites:** [021-commutative-monoids T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T005 Implement the public ordered fold equations fold([])=1 and fold(a::l)=a*fold(l), their additive counterparts, and natural powers. Use the actual selected commutative structure for finite unordered sum/product binders and occurrence folds; do not discard multiplicity. Execute the published derived bodies where grounded in existing primitives; bind only genuine missing primitive computations, not a native functor route or second fold language.
  **After:** T004, [005-catalogue-foundation-and-release T199](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_ordered_commutative_fold_laws` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 6: T006

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_folds.py, README.md, specs/021-commutative-monoids/tasks.md

**Complete unit case to implement:** `tests/public_contracts/test_selected_folds.py::test_fold_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

**Actual native release working case:** `tests/public_contracts/test_selected_folds.py::test_working_constructor`. Construct the lawful finite-table monoid End(Fin2) once from its four actual functions, composition table and identity function. Its retained multiplication on t=swap and c0=constant0 yields a function sending0 to1 under a*b=a∘b; no free-monoid release is required. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. Repeat the same registered native request on the actual published tuple after publication; metadata identity alone does not satisfy this check.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The mandatory release-identity milestone checks the actual formal/contract/native revisions, generated interface and existing completed component qualifications; it does not repeat them. The full `tests/public_contracts/test_selected_folds.py::test_fold_publication` constructor/action/invalid/fresh-consumer qualification remains a mandatory pre-publication milestone outside focused hooks, followed by actual published-tuple identity.

**Actual public input prerequisites:** [021-commutative-monoids T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T006 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T005, [005-catalogue-foundation-and-release T200](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.

**Preserved complete release identity check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_folds.py::test_interface_tuple_identity` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.


## Narrow public interface: selected-divisibility

**Complete receiving scope:** Normalized gcd on exact scalar and polynomial inputs. A separately allocated native
implementer owns these three tasks; the formal constructor/action/release
tasks have a separate lean-categories implementer. These tasks complete the
linked narrow interface and publish its actual revision. They do not mark any
full category version complete and do not wait for a consuming CAS task.

**Admitted native domain:** The actual declared normalized-GCD/UFD restriction on Z, Z[x] and K[x] for each admitted exact field K, with its lawful coefficient object and selected polynomial parent. Finite indexed inputs include empty/all-zero families. The general commutative-monoid category alone does not guarantee this operation, and a UFD is not silently given a Bézout ideal comparison.

**Exact mathematical source:** [005-catalogue-foundation-and-release T201/T202/T203](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md),
with the complete [typed values, actions and laws](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-divisibility). The public
families include `mor.sets.gcd`. Those are mathematical public families; a checked
derived family is evaluated by the common kernel, not given a synthetic native
port. Constructor arguments and selected maps are actual public values at
their checked dependent types. No retained constructor history, ancestor
payload or representation-specific transport rule is admitted.

The focused selectors below are planned ordinary public-contract tests, using
feature000's existing route and the published recorder from the first setup
or invocation. They consume no protected CAS test source or expected answers.
The linked full typed obligations remain binding beyond these separating cases.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_divisibility.py

**Complete unit case to implement:** `tests/public_contracts/test_selected_divisibility.py::test_gcd_input_contract`.

Construct integer inputs, zero/nonzero polynomials over Z and Q, and a polynomial over an admitted finite exact field through the public input APIs. Verify selected coefficient/parent identities and actual zero polynomial handling. Pass the same-shaped polynomial from a different coefficient parent and require the appropriate explicit coefficient map or rejection; no equality-by-printing conversion is admitted.

**Single-request working case to implement:** `tests/public_contracts/test_selected_divisibility.py::test_working_constructor`. Construct the public rational polynomial p=x²−1 through the already defined coefficient/polynomial input interface once. Its retained evaluation at2 is3 in the selected rational scalar object. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The complete fixed controls above and every linked constructor/action clause remain mandatory at this unit's full milestone. The working selector performs only its separate single request and dependent continuation.

- [ ] T007 Consume formal005 T201’s complete public scalar/polynomial input publication, including named integers/rationals, the selected exact field, actual Polynomial(R) object and carrier comparisons, and the normalization/Associates structure. Bind those genuine constructors and the existing Sage ZZ/PolynomialRing native values with exact coefficient maps. Preserve a polynomial and its parent; an arbitrary expression string or unrelated equal-degree value is not that input. This task does not wait for completed Sets@3, a complete Rings version or a factorization programme. The reduction control uses the actual obj.commutative_rings.integers_mod at 2 and mor.commutative_rings.integer_coefficients for q:ℤ→ℤ/2.
  **After:** [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core), [005-catalogue-foundation-and-release T201](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md), [contract001 T023/T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_gcd_input_contract` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_divisibility.py

**Complete unit case to implement:** `tests/public_contracts/test_selected_divisibility.py::test_normalized_gcd_laws`.

Check gcd of an empty family and an all-zero family is0, a negative integer pair has the declared normalized result, and field-polynomial gcd is monic. For (2,x) in Z[x], gcd is1 but the ideal need not be the unit ideal: the actual reduction/evaluation map to F2 kills2 andx and sends1 to1. This public map control and the formal source law exclude the false Bézout comparison without requiring a full ideal solver. Check permitted integer/field PID comparisons at their actual selected maps and retain multiplicity/order-independent family inputs.

**Single-request working case to implement:** `tests/public_contracts/test_selected_divisibility.py::test_working_action`. Request the normalized divisibility gcd of2 andx in the prepared Z[x] once and require the polynomial1. The full generated-ideal distinction and all other gcd controls remain milestone obligations. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_working_action`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The complete fixed controls above and every linked constructor/action clause remain mandatory at this unit's full milestone. The working selector performs only its separate single request and dependent continuation.

**Actual public input prerequisites:** [021-commutative-monoids T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T008 Use the selected native normalized gcd family, retaining the actual finite input maps into its parent. Check normalized output, divisibility of every input and the universal common-divisor implication at the formal domain; compare the binary integer result with the existing declared specialization. Empty/all-zero input gives0. Normalize nonzero integer polynomials by positive leading coefficient and field polynomials to monic. Invoke a span/ideal generator comparison only under its actual declared Bézout/PID hypothesis. Evaluate the checked public composite φ(p)=Polynomials.evaluationAlong ℤ (ℤ/2) q (p,0)=eval₂ q 0 p through mor.sets.polynomial_selected_evaluation. It has φ(2)=φ(x)=0 and φ(1)=1≠0; this supplies the fixed non-Bézout control without an ideal solver or a new primitive.
  **After:** T007, [005-catalogue-foundation-and-release T202](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_normalized_gcd_laws` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 9: T009

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_selected_divisibility.py, README.md, specs/021-commutative-monoids/tasks.md

**Complete unit case to implement:** `tests/public_contracts/test_selected_divisibility.py::test_gcd_publication`.

From a fresh consumer process, obtain the objects and callable maps through the advertised public interface and repeat the complete constructor/action controls, including wrong-domain and wrong-map negatives. Keep independently obtained native values usable without a saved initializer. Require the full linked mathematical domain and every declared continuation, not only the examples above; record the exact published producer tuple.

**Actual native release working case:** `tests/public_contracts/test_selected_divisibility.py::test_working_constructor`. Construct the public rational polynomial p=x²−1 through the already defined coefficient/polynomial input interface once. Its retained evaluation at2 is3 in the selected rational scalar object. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. Repeat the same registered native request on the actual published tuple after publication; metadata identity alone does not satisfy this check.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

The mandatory release-identity milestone checks the actual formal/contract/native revisions, generated interface and existing completed component qualifications; it does not repeat them. The full `tests/public_contracts/test_selected_divisibility.py::test_gcd_publication` constructor/action/invalid/fresh-consumer qualification remains a mandatory pre-publication milestone outside focused hooks, followed by actual published-tuple identity.

**Actual public input prerequisites:** [021-commutative-monoids T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T009 Run the complete owner-local public conformance for this exact narrow domain, including every linked typed value, map/action, defining equation, admission condition and selected comparison. Reuse the two preceding selectors and exercise all additional required public continuations. Publish the compatible formal/contract/native tuple only after it passes, then deliver that actual revision to every receiving category task listed by the owner map. The consumer separately pins this completed producer; its acceptance is not a prerequisite to this release.
  **After:** T008, [005-catalogue-foundation-and-release T203](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** the complete typed scope at this task's boundary
  passes through the actual native program and public binding, with its
  declared domain and actual returned maps. Existing mathematical claims
  cannot be replaced by a scalar, serialized recipe or scenario-fed reply.
  **Publication check:** `just test-push` on the actual outgoing revision,
  followed by the complete fresh-consumer narrow-interface check.

**Preserved complete release identity check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_divisibility.py::test_interface_tuple_identity` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.
