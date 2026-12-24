# Tasks: Linear Orders category implementation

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

**Domain:** Ordinary and reversed Fin(n) for arbitrary admitted n, their actual selected relations, monotone maps and forgetful action. Foundation/FiniteOrders obj.linear_orders.fin_ordinary/fin_reverse and Foundation/PowerSets fun.linear_orders.to_partial_orders, fun.linear_orders.forget, op.linear_orders.le/lt. Co-develop PartialOrders@0 and the finite set graph/product domain of Sets@0/1, not named scalar orders. The complete [Version 0](spec.md#version-0) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T016](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.linear_orders@0`. **Formal implementer:** [005-catalogue-foundation-and-release T057/T058/T059](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T057](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T058](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T059](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a04). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.LinearOrders.V0`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use the selected finite relation and Sage finite-poset is_chain/is_poset_morphism/dual APIs. Totality is checked after partial-order admission; native sorting or choosing a linear extension changes the object and is forbidden.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-0). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 1: T001

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v0.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: For n∈ℕ, FinOrder(n),ReverseFinOrder(n)∈Ob(LinearOrders), the actual Fin(n) with its usual order and with the dual order.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Fixed constructor/admission control:** On labels{0,1,2}, construct the chosen order2<0<1 and its dual on the same carrier. Reject the partial order with0,1 incomparable as a linear order. The empty relation on the empty carrier is total.

**Single-request working case to implement:** `tests/public_contracts/test_009_linear_orders_v0.py::test_working_constructor`. Construct the named ordinary Fin(3) order from the admitted domain. Invoke returned≤ and< at(0,2):both True, retaining actual Fin3. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

**Actual public input prerequisites:** [001-sets T027](../001-sets/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T001 Bind the native constructors and primitive computations for
  `cat.linear_orders@0`, including `obj.linear_orders.fin_ordinary`, `obj.linear_orders.fin_reverse`, `op.linear_orders.le`, `op.linear_orders.lt`, on each port's complete declared
  Version 0 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Use the explicit selected chain Poset and its dual or actual comparison on integer positions, keeping the label bijection. Sage FinitePoset.is_lequal/is_less_than implements the relation. Reversal of a chosen order is not reversing engine sort order on values.
  **After:** cas-dsl T172 and formal constructor/input child [T057](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 2: T002

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v0.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: The covariant order-dual functor LinOrd→LinOrd reverses the selected order and leaves the underlying map direction and function unchanged. Use its actual inverse equivalence, with unit Id→dual∘dual and inverse component, and compatibility with the forgetful functor. The registered carrier natural isomorphism compares LinearOrders→PartialOrders→Sets with LinearOrders→Sets, including actual inverse components and naturality for every map. No general product of linear orders is required: two two-element chains have no product in LinOrd.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [009-linear-orders T001](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** The map to0<1 sending2,0↦0 and1↦1 is weakly monotone but not strictly monotone. Its underlying function is unchanged when both orders are dualized. Check dual² comparisons on all points, nonidentity composition, and both weak/strict relations at their exact public owners.

**Single-request working case to implement:** `tests/public_contracts/test_009_linear_orders_v0.py::test_working_action`. On the supplied selected source order2<0<1, apply the underlying-function action to the admitted monotone map f(2)=f(0)=0,f(1)=1 into0<1. Retain its actual value at0, namely0, and apply the target ranking, obtaining0. The original full non-strict/strict controls remain unchanged. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v0.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T002 Implement the arrow actions of `cat.linear_orders@0` that compute a
  value: application of a monotone map to a point, composition, the opposite
  order on objects and maps, and the target ranking of the result. The functors
  `fun.linear_orders.to_partial_orders` and `fun.linear_orders.forget` and the
  comparisons `cmp.linear_orders.carrier` and `cmp.linear_orders.double_dual`
  leave the underlying function unchanged; the system applies them itself, they
  cause no call, and they are neither claimed in `leaves.json` nor implemented in
  a backend. The test uses their results as ordinary inputs of the next call. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 0](spec.md#version-0) requires
  them. **After:** T001 and formal map/action child [T058](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 3: T003

Paths: leaves.json, README.md, specs/009-linear-orders/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v0.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v0.py::test_version_contract`.

Run the complete public contract for this exact Version 0: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [009-linear-orders T002](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Complete every selected Fin(n), reversal, forgetful and relation-family comparison without inferring a relation from numeric label order or evaluated agreement alone.

**Mandatory release identity control:** implement `tests/public_contracts/test_009_linear_orders_v0.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_009_linear_orders_v0.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_009_linear_orders_v0.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Construct the named ordinary Fin(3) order from the admitted domain. Invoke returned≤ and< at(0,2):both True, retaining actual Fin3. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v0.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T003 Publish and integrate the complete `cat.linear_orders@0`.
  **After:** T001, T002, the exact formal law/release child
  [T059](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T016.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 0 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T016 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Version 1

**Domain:** Named natural, integer, rational and selected exact algebraic real order domains from Foundation/PowerSets obj.linear_orders.naturals/integers/rationals/reals. Exact order and strict comparison at their native points, including the admitted rational error bounds of approximations. Retain actual inclusions and selected order structure; do not impose this order on complex points. The complete [Version 1](spec.md#version-1) and
[mathematical API](spec.md#mathematical-api) are binding. Preserve every earlier
port on its declared admitted inputs and extend that port only where this
version explicitly requires it; new carriers do not enlarge every port's domain.

**Parent integration:** [cas-dsl T085](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/earlier-task-records.md),
`cat.linear_orders@1`. **Formal implementer:** [005-catalogue-foundation-and-release T060/T061/T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
Its separate constructor/input task is [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md),
map/action task is [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and full-law release task is
[T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), at this exact version's scope in
[the formal owner matrix](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md).


**Fixed typed public obligations:** [A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a01), [A02](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a02), [A03](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a03), [A04](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a04), [A05](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#009-linear-orders-a05). These are the actual fixed
value/input, action and law statements for this complete version, at
`CasCatalogue.CategoryVersionChecks.LinearOrders.V1`. Each row
binds the corresponding `Axx.values`, `Axx.actions` and `Axx.laws` assertions.
The complete owner-local milestone checks every clause through the actual
public binding on that port's declared admitted inputs. The fixed working
cases below do not replace any row or enlarge a port's domain. The mathematical
statements and exact parameter types stay at the linked formal owner.

**Selected native algorithm and complete binding correspondence:** Use native exact ZZ/QQ/AA comparison and the selected scalar inclusions, with certified rational enclosures for the required approximation relation. The later narrow real/NNReal provider supplies its exact public inputs where used; complex values have no order.

Use the actual routines/source and admitted domains in [native research](research.md) and [the full specification](spec.md#version-1). Apply the [complete native binding requirement](../README.md#implementation-task-rules), including the full-domain argument for this selected algorithm and the actual wrapper conversions. The independent cases below are required separating controls, not a replacement for that argument.

### Unit 4: T004

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v1.py::test_constructor_contract`.

Exercise the actual public constructor or primitive family below at each newly admitted input form, including its specified empty, degenerate or invalid boundary when present. Obtain each selected field by its public API and check the stated type, actual parameter and defining equation; reject an input outside that family's declared domain. The exact defining public contract is: The selected ordered ℕ,ℤ,ℚ,ℝ are objects of LinearOrders. Extend le_L,lt_L and the two forgetful actions to their admitted exact points.

**Complete fixed case obligations:** Implement every linked A-row value/input telescope, dependent parameter, constructor admission and defining projection at its stated native domain. Check all constructor clauses at the complete unit milestone; all fixed constructor/admission controls below remain mandatory at that milestone; the separate working case selects only its stated request. An actual field is checked by its public API even when the family is derived. Do not treat the later formal proof as a native execution result.

**Actual public input prerequisites:** [001-sets T007](../001-sets/tasks.md), [009-linear-orders T001](tasks.md), [009-linear-orders T009](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed constructor/admission control:** Use-3,0,5 in ZZ,1/3 and2/5 in QQ and the positively selected algebraic root of x²-2 through its actual public point producer. Require1<s<2, with the selected rational inclusion explicit. Reject a nonreal complex point at the real-order boundary.

**Single-request working case to implement:** `tests/public_contracts/test_009_linear_orders_v1.py::test_working_constructor`. Request the named rational linear-order object and its actual point 1/3; retain that point and compare it with 2/5 in the same order, obtaining True for 1/3 < 2/5 by 5 < 6 after multiplying by 15. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T004 Bind the native constructors and primitive computations for
  `cat.linear_orders@1`, including `obj.linear_orders.naturals`, `obj.linear_orders.integers`, `obj.linear_orders.rationals`, `obj.linear_orders.reals`, on each port's complete declared
  Version 1 input domain. Preserve previous admitted inputs and implement
  every expressly required per-port extension. Use the existing public SDK, the accepted primitive signatures and
  exact category registrations; derived compositions require no extra port.
  **Native work:** Native ZZ, QQ, AA exact comparisons on their admitted domains, with actual scalar inclusions; see Sets@4 for certified interval bounds. Order properties/forget action are formal; no separate numeric engine.
  **After:** cas-dsl T172 and formal constructor/input child [T060](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** every
  required primitive returns its complete typed result,
  with the actual parameters, objects and selected maps required by the API.

### Unit 5: T005

Paths: :(glob)backends/**, leaves.json, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v1.py::test_arrow_contract`.

Invoke the returned public arrows in later framed requests at their actual endpoints. Check the following family's defining equation, its identity and composition law where it is functorial, and both directions where an isomorphism is required. Also exercise the specification's stated nearby non-morphism or wrong-endpoint control. The exact defining public contract is: The selected ordered ℕ,ℤ,ℚ,ℝ are objects of LinearOrders. Extend le_L,lt_L and the two forgetful actions to their admitted exact points.

**Complete fixed case obligations:** Implement every linked A-row action and law clause with actual public arrows and subsequent invocations, including the specified identity/composition, universal-property, inverse and comparison-square obligations. The complete action milestone checks every fixed statement and invalid control; all separating map controls below remain mandatory at that milestone; the separate working case selects only its stated request; no result is inferred from a carrier summary.

**Actual public input prerequisites:** [009-linear-orders T002](tasks.md), [009-linear-orders T004](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed map/continuation control:** For ε=2^-80, exact comparisons distinguish s-ε<s<s+ε. Invoke scalar inclusion and dual-order maps and check the relation/carrier comparisons at the same points. Validate the returned approximation's strict bound against s; decimal tolerance is not an equality/order oracle.

**Single-request working case to implement:** `tests/public_contracts/test_009_linear_orders_v1.py::test_working_action`. Request the supplied dual-order map on the selected QQ order and apply it to 1/3. Retain the returned point in the dual parent; comparison with the image of 2/5 gives image(2/5) <_dual image(1/3), with underlying scalar 1/3 unchanged. Prepare the actual public inputs and qualified manifest/interpreter before this check; its result/map applications are dependent continuations of this one request. This is a future ordinary test, not an executed result. Every other constructor/action/domain/invalid control remains in the complete unit/version milestone.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v1.py::test_working_action`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T005 Connect the arrow actions and public continuations for
  `cat.linear_orders@1`, including the actual arrows, structural actions, defining maps and comparisons in the version-tagged API. Use source public API results as
  target-constructor inputs, with actual endpoints, defining maps, mediators
  and both comparison maps wherever [Version 1](spec.md#version-1) requires
  them. **After:** T004 and formal map/action child [T061](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md).
  **Commit check:** the exact focused working-step command above through `just test-commit`. **Acceptance:** identities,
  nonidentity maps, composition and the complete
  declared continuations work on their specified input domains; the specification's invalid
  nearby inputs remain invalid. A scalar invariant does not replace a map.

### Unit 6: T006

Paths: leaves.json, README.md, specs/009-linear-orders/tasks.md, :(glob)records/timing/**, tests/public_contracts/test_009_linear_orders_v1.py

**Exact semantic case to implement:** `tests/public_contracts/test_009_linear_orders_v1.py::test_version_contract`.

Run the complete public contract for this exact Version 1: every API row through that version on its own declared admitted inputs, and every explicit extension of those inputs in this version. Reuse the two exact constructor/arrow cases above and execute each additional required result field and continuation from the linked version. Check every advertised constructor, operation and returned arrow through the actual registered program on the pinned formal/contract/native tuple. Prior finite-only ports remain finite-only unless their source requirements explicitly extend them. This public conformance check is separate from the named cas-dsl consumer's protected full mathematical acceptance. That consumer pins this completed native release and must pass its unchanged acceptance before the global version is complete; its completion is not a prerequisite to this producer.

**Complete fixed case obligations:** The version selector above runs the complete linked A-row values/actions/laws conformance and all version-specific domain extensions through the published program. It verifies the actual formal/contract/native revision tuple. No unchecked row, continuation or invalid-boundary obligation may be omitted from publication.

**Actual public input prerequisites:** [009-linear-orders T003](tasks.md), [009-linear-orders T005](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

**Fixed full release control:** Retain all N/Z/Q/exact-real and approximation clauses at their admitted domains, with actual selected inclusions. The native comparison source must justify exactification on undecided finite intervals rather than silently return an approximate answer.

**Mandatory release identity control:** implement `tests/public_contracts/test_009_linear_orders_v1.py::test_version_identity` to check the actual current formal/contract/native revisions, generated domain/port identity and already completed component qualification for this candidate. A stale revision, different manifest or missing qualified component fails. It does not re-execute version conformance and creates no completion registry. The entire `tests/public_contracts/test_009_linear_orders_v1.py::test_version_contract` qualification, all preceding constructor/action cases and every additional A-row/domain continuation remain a mandatory pre-publication milestone. Publish only that qualified tuple, then verify its identity from the actual release before the separate CAS consumer pins it.

**Actual native release working case:** reuse `tests/public_contracts/test_009_linear_orders_v1.py::test_working_constructor` on the actual candidate tuple, and on the actual published tuple after publication. Request the named rational linear-order object and its actual point 1/3; retain that point and compare it with 2/5 in the same order, obtaining True for 1/3 < 2/5 by 5 < 6 after multiplying by 15. It invokes the registered native provider and its retained result; metadata identity does not substitute for execution. The entire version contract and all identity/full-domain checks below remain mandatory milestones.

**Focused working-step command:** `just test-file backends/sage_symbolic.py tests/public_contracts/test_009_linear_orders_v1.py::test_working_constructor`. Use the prepared exact interpreter and manifest executable/ordered argv; no setup, environment synchronization or native build occurs in this check. The existing `just test-commit` gate selects this case only. Full unit/version acceptance is an explicit milestone outside focused hooks.

- [ ] T006 Publish and integrate the complete `cat.linear_orders@1`.
  **After:** T004, T005 and the complete previous-version release T003, the exact formal law/release child
  [T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/replaced-tasks.md), and every exact published contract form named
  above for this domain. Run real public-protocol wiring checks and supply the compatible
  revision to the separate cas-dsl implementer of T085.
  **Commit check:** the exact focused native command above through `just test-commit`. **Milestone push check:** `just
  test-push` and the complete owner-local public Version 1 conformance.
  **Acceptance:** publish the compatible revision only after every required
  native public constructor, operation, result field and continuing-map
  obligation has passed on its declared domain. This native release does not
  wait on its CAS consumer. The separate consumer then pins this revision and
  completes the unchanged original T085 protected acceptance;
  neither that parent nor the global category version is complete from the
  native release alone.
  Provider code uses no protected acceptance fixtures or expected answers;
  missing required computations are repaired at their owner before closure.

## Narrow public interface: selected-real-order-inputs

**Owner and scope:** a separate native implementer completes T007–T009 after
CAS T172. The separate mathematical implementer publishes
[formal005 T210/T211/T212](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md)
and the exact [real-order/root/subtype families](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/declaration-producers.md#selected-real-order-inputs).
Use the existing real carrier, rational inclusion and NNReal subtype. Native
point admission covers exact QQ/AA values; the public route for an algebraic
real is the actual Isolates subobject of Polynomial(Q)×Q×Q and its total
root map, not an opaque AA descriptor, decimal or remembered isolating recipe.
Formal all-real laws and algebraic coverage remain upstream. This complete
narrow release closes no full LinearOrders, Fields, Sets or analytic version.

**Selected algorithm and binding:** consume actual rational/polynomial values
from021 T007. For p≠0 and a<b, use the mature Sage rational-polynomial
`p.roots(ring=AA, multiplicities=False)` path, retain the distinct roots
satisfying the two exact strict inequalities a<r<b, and admit exactly one.
Sage10.6 [polynomial_element.pyx](https://github.com/sagemath/sage/blob/b8f98e7c7c3804caffcf203789a03533bd40c41c/src/sage/rings/polynomial/polynomial_element.pyx)
and [real_roots.pyx](https://github.com/sagemath/sage/blob/b8f98e7c7c3804caffcf203789a03533bd40c41c/src/sage/rings/polynomial/real_roots.pyx)
provide the exact algebraic-root route with squarefree decomposition. Do not
use numeric roots, skip squarefree handling, or assume AA.polynomial_root
checks isolation/multiplicity: its documented constructor does not.
[qqbar.py](https://github.com/sagemath/sage/blob/b8f98e7c7c3804caffcf203789a03533bd40c41c/src/sage/rings/qqbar.py)
compares rationals/isolating intervals and falls back to exact sign and
exactification. Qualify these same supported APIs at the actual selected
runtime revision. Establish completeness of the distinct-root enumeration,
strict filter and native/public parent interpretation for every admitted
rational polynomial and interval, and use the formal coverage theorem for
every real algebraic point. Sampling or floating tolerance is insufficient.
The admitted I value is the actual mathematical subtype with public p/a/b
projections. Its root result is an ordinary real point: later transport
uses real APIs and cannot recover or replay its construction history.
Proof-indexed admission is checked as a whole family before proof erasure;
the native success/invalid convention decides the predicate on actual
nonproof inputs. No proof packet, Option codec or new contract form is needed.

### Unit 7: T007

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_selected_real_order.py, :(glob)records/timing/**

**Single-request working case to implement:** `tests/public_contracts/test_selected_real_order.py::test_working_constructor`. With the actual public polynomial x²−2 and rational bounds1,2 prepared, make one Isolates admission request for that triple. Apply the public total root map to the returned admitted point as its dependent continuation; the resulting actual real s lies strictly between1 and2 and satisfies s²=2. No AA packet or new composite native port is a public argument. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

**Actual public input prerequisites:** [021-commutative-monoids T007](../021-commutative-monoids/tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T007 Bind the actual rational-polynomial/rational-bound inputs and
  generated exact Isolates object, inclusion/projections and admission
  references. Consume the actual ordinary generated binding and
  `obj.sets.isolated_real_root_inputs`,
  `incl.sets.isolated_real_root_inputs`, and
  `mor.sets.isolated_real_root_admit` signatures. Include the selected
  real ordered carrier and exact nonnegative subtype input/admission
  signatures. Do not infer a scalar parent from a printed numeral.
  **Fixed control:** p=x²−2 on(1,2) and(−2,−1) admit distinct input
  points; (x²−2)² on(1,2) also admits. The polynomial
  x(x−1)(x−2) on(0,2) admits despite its two endpoint roots.
  Zero p, reversed bounds, x²−2 on(−2,2), x on(0,1) and x−1
  on(0,1) reject. Public inclusion/projections return the exact
  supplied polynomial and rational bounds for every accepted I point.
  A wrong coefficient parent or a raw AA/decimal descriptor fails the
  declared input role. These are actual framed native calls.
  **After:** CAS T172; formal005 T210; complete
  [021 T007](../021-commutative-monoids/tasks.md)'s rational/polynomial
  constructor interface, independently of gcd T008/T009. Existing
  contract002's generated exact-reference/admission grammar applies;
  this is not the broader real/complex T024 form programme.
  **Complete unit acceptance:** formal T210's constructor stage includes
  the actual root value. Invoke total `mor.sets.isolated_real_root` on
  each admitted I point, check strict interval/evaluation and the unique
  root specified by that point; the two positive repeated-polynomial
  presentations yield the same positive root. NNReal point admission
  accepts that root and0, rejects its negative and preserves the original
  real point through inclusion. These actual rho/subtype value clauses
  are complete here before T008 adds order/arithmetic/map continuations.
  Every constructor/admission clause and ordered public/native
  interpretation works on the complete declared exact domain.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_isolating_input_admission` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 8: T008

Paths: :(glob)backends/**, leaves.json, tests/public_contracts/test_selected_real_order.py, :(glob)records/timing/**

**Single-request working case to implement:** `tests/public_contracts/test_selected_real_order.py::test_working_action`. With that actual real s and ε=1/2^80 prepared, invoke the selected real-order comparison s−ε<s once and require true. The same actual selected scalar parent and typed points are retained. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. All other fixed controls below remain mandatory in the complete unit milestone.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_working_action`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

**Actual public input prerequisites:** [009-linear-orders T007](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T008 Bind total `mor.sets.isolated_real_root` at the actual I→R
  signature, exact rational/real order and equality, and the genuine
  NNReal point admission/inclusion/zero/addition/maximum families.
  Invoke returned arrows in later requests with their true endpoints.
  Any general nonnegative factor h⁺ derives from the checked public
  family with its whole-source hypothesis; add no native solver for an
  arbitrary infinite universal predicate and no forwarding port.
  **Fixed control:** the two positive presentations x²−2 and its square
  return the same s>0 with s²=2; the negative interval returns −s,
  and x(x−1)(x−2),(0,2) returns1. With ε=1/2^80 require
  s−ε<s<s+ε exactly. NNReal admission accepts s and0, rejects −s,
  and its inclusion returns the original actual real point without
  clamping. Addition/max commute with that inclusion; rational
  inclusion preserves the displayed exact comparisons. For an actual
  finite public map with values0,s, check the unique nonnegative lift
  and inclusion equation; a map with a negative value is not admitted
  to that declared source. A wrong ambient or expired map rejects.
  **After:** T007 and formal005 T211. **Complete unit acceptance:**
  all ordered/subtype/rational-comparison and root-map application
  clauses hold throughout the declared exact domain with the actual
  native/public interpretation, including representation-independent
  equality of different admitted presentations. No root history travels
  with a returned real point.

**Preserved complete unit check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_exact_root_order_and_nonnegative_maps` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.

### Unit 9: T009

Paths: leaves.json, README.md, specs/009-linear-orders/tasks.md, tests/public_contracts/test_selected_real_order.py, :(glob)records/timing/**

**Actual native release working case:** `tests/public_contracts/test_selected_real_order.py::test_working_constructor`. With the actual public polynomial x²−2 and rational bounds1,2 prepared, make one Isolates admission request for that triple. Apply the public total root map to the returned admitted point as its dependent continuation; the resulting actual real s lies strictly between1 and2 and satisfies s²=2. No AA packet or new composite native port is a public argument. The qualified manifest/interpreter and actual public arguments are prepared before this command; applications of its retained result are dependent continuations of this one request. This future ordinary case is not an executed result. Repeat the same registered native request on the actual published tuple after publication; metadata identity alone does not satisfy this check.

**Focused working-step command:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_working_constructor`, selected by the existing `just test-commit` gate on the prepared tuple; no environment synchronization, producer build or installation occurs inside it.

**Actual public input prerequisites:** [009-linear-orders T008](tasks.md). These complete native phase interfaces must supply the actual admitted objects, maps or continuations used here before this unit runs. A constructor or action child publishes its exact qualified interface; it does not claim the whole category version. Formal-only declarations and internal engine calls are not additional native providers.

- [ ] T009 Complete and publish the entire narrow real-order/NNReal/root
  interface. **After:** T007/T008 and formal005 T212's complete
  checked publication/coverage laws. Before publication run
  `tests/public_contracts/test_selected_real_order.py::test_real_order_publication`
  plus every preceding input/action control and all remaining declared
  endpoint, admission, comparison and fresh-call obligations. This is
  a full milestone outside focused hooks. The ordinary outgoing check
  publishes the exact formal/contract/native tuple; a fresh process
  then verifies that same published identity and real returned-map
  behavior. Deliver it to Metric083 constructor/action/release
  consumers without waiting for those consumers. The complete
  strict-ball receiver cases at083 preserve their separate acceptance.

**Preserved complete release identity check:** `just test-file backends/sage_backend.py tests/public_contracts/test_selected_real_order.py::test_real_order_tuple_identity` remains mandatory at the full milestone together with every declared constructor/action/invalid/domain/publication control. It is not the working-step selection.
