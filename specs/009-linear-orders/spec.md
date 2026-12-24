# Linear Orders category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.linear_orders`. **Original source demand:** `cat.linear_orders`: [reconstructed_extensions_20261024.complete.rx01.ordinary_relation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx01-selected-orders.cas#L12).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catlinear_orders-linearorders) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [rx01-selected-orders.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx01-selected-orders.cas). Required closure: Selected ordinary/reversed Fin order and actual order-map comparison; [001-sets](../001-sets/spec.md) finite maps.

**@1.** [numbers.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/numbers.cas), [exact-algebraic.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/exact-algebraic.cas). Required closure: Exact scalar comparison on the selected order; [020-rings](../020-rings/spec.md), [023-fields](../023-fields/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For n∈ℕ, FinOrder(n),ReverseFinOrder(n)∈Ob(LinearOrders), the actual Fin(n) with its usual order and with the dual order. | obj.linear_orders.fin_ordinary, obj.linear_orders.fin_reverse. **Original source demand:** `obj.linear_orders.fin_ordinary`: [reconstructed_extensions_20261024.complete.rx01.ordinary_cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx01-selected-orders.cas#L6); `obj.linear_orders.fin_reverse`: [reconstructed_extensions_20261024.complete.rx01.ordinary_cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx01-selected-orders.cas#L6). |
| @0 | For finite X∈Ob(Sets) with a supplied exact reflexive, antisymmetric, transitive relation R, require ∀x,y∈X, xRy or yRx and construct the actual LinOrd object L on X, including X=∅. Reject a valid nontotal relation; do not select a linear extension. Monotone f:U(L)⟶U(K) determines a morphism L⟶_LinearOrders K; strict preservation is not required. The forgetful functor to PartialOrders is full and faithful on these objects. | LinOrd; required general finite relation constructor only on admitted explicit tables. |
| @0 | For L∈Ob(LinearOrders), le_L,lt_L:U(L)×U(L)⟶Ω. The actual functors LinearOrders⥤PartialOrders and LinearOrders⥤Sets act on the selected objects and monotone maps. | op.linear_orders.le, op.linear_orders.lt, fun.linear_orders.to_partial_orders, fun.linear_orders.forget; whole selected order and map. **Original source demand:** `fun.linear_orders.forget`: [reconstructed_extensions_20261024.complete.rx01.ordinary_cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx01-selected-orders.cas#L6); `op.linear_orders.le`: [comprehension.card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L49); `op.linear_orders.lt`: [factorization.approximation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/factorization.cas#L22). |
| @0 | The covariant order-dual functor LinOrd→LinOrd reverses the selected order and leaves the underlying map direction and function unchanged. Use its actual inverse equivalence, with unit Id→dual∘dual and inverse component, and compatibility with the forgetful functor. The registered carrier natural isomorphism compares LinearOrders→PartialOrders→Sets with LinearOrders→Sets, including actual inverse components and naturality for every map. No general product of linear orders is required: two two-element chains have no product in LinOrd. | Mathlib LinOrd.dual, LinOrd.dualEquiv, PowerSets.linearOrdersCarrierComparison (cmp.linear_orders.carrier); register the dual functor, `cmp.linear_orders.double_dual` from dualEquiv.unitIso, and needed finite constructor at the formal owner. |
| @1 | The selected ordered ℕ,ℤ,ℚ,ℝ are objects of LinearOrders. Extend le_L,lt_L and the two forgetful actions to their admitted exact points. | obj.linear_orders.naturals, obj.linear_orders.integers, obj.linear_orders.rationals, obj.linear_orders.reals; exact rational/algebraic real comparisons. **Original source demand:** `obj.linear_orders.integers`: [comprehension.card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L49); `obj.linear_orders.naturals`: [C12.1](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md#L93); `obj.linear_orders.reals`: [factorization.approximation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/factorization.cas#L22). |

## Version 0

Ordinary and reversed Fin(n) for arbitrary admitted n, their actual selected relations, monotone maps and forgetful action. Foundation/FiniteOrders obj.linear_orders.fin_ordinary/fin_reverse and Foundation/PowerSets fun.linear_orders.to_partial_orders, fun.linear_orders.forget, op.linear_orders.le/lt. Co-develop PartialOrders@0 and the finite set graph/product domain of Sets@0/1, not named scalar orders. The same point data may have different chosen orders. Execute [finite-linear-orders-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-linear-orders-v0.cas) and reject [non-total-linear-order.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/spike/negative/non-total-linear-order.cas).

## Version 1

Named natural, integer, rational and selected exact algebraic real order domains from Foundation/PowerSets obj.linear_orders.naturals/integers/rationals/reals. Exact order and strict comparison at their native points, including the admitted rational error bounds of approximations. Retain actual inclusions and selected order structure; do not impose this order on complex points.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
