# Linear Orders category implementation

Category: `cat.linear_orders`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For n∈ℕ, FinOrder(n),ReverseFinOrder(n)∈Ob(LinearOrders), the actual Fin(n) with its usual order and with the dual order. | obj.linear_orders.fin_ordinary, obj.linear_orders.fin_reverse. |
| @0 | For X∈Ob(Sets) with a supplied total partial-order relation, construct the actual LinOrd object L; monotone f:U(L)⟶U(K) determines a morphism L⟶_LinearOrders K. | LinOrd; required general finite relation constructor only on admitted explicit tables. |
| @0 | For L∈Ob(LinearOrders), le_L,lt_L:U(L)×U(L)⟶Ω. The actual functors LinearOrders⥤PartialOrders and LinearOrders⥤Sets act on the selected objects and monotone maps. | op.linear_orders.le, op.linear_orders.lt, fun.linear_orders.to_partial_orders, fun.linear_orders.forget; whole selected order and map. |
| @0 | For a nonempty finite family compute its min/max with the order inequalities. A finite linear order L has the unique order isomorphism L≅Fin(n), where position(x) is the finite natural observation of card{y:y<x}. Sorting a finite list chooses a permutation of positions whose transported list is nondecreasing, retaining repetitions. | Actual finite order and enumeration comparison. |
| @0 | Opposite order, ordered subtype, closed/open/half-open intervals and actual monotone/embedding map actions. The selected order, not native sorting of labels, determines comparisons. | OrderDual, interval subobjects and order-preserving maps. |
| @1 | The selected ordered ℕ,ℤ,ℚ,ℝ are objects of LinearOrders. Extend le_L,lt_L and the two forgetful actions to their admitted exact points. | obj.linear_orders.naturals, obj.linear_orders.integers, obj.linear_orders.rationals, obj.linear_orders.reals; exact rational/algebraic real comparisons. |
| @1 | Extend finite extrema and intervals to ℕ,ℤ,ℚ and selected real-algebraic values; floor and ceiling on ℚ/ℝ yield the integer point n characterized respectively by n≤x<n+1 and n−1<x≤n. Sup/inf of infinite subsets use the admitted completeness and bound hypotheses, not a generic decision oracle. | Actual ordered scalar maps and selected number-system inclusions. |

## Version 0

Ordinary and reversed Fin(n) for arbitrary admitted n, their actual selected relations, monotone maps and forgetful action. Foundation/FiniteOrders obj.linear_orders.fin_ordinary/fin_reverse and Foundation/PowerSets fun.linear_orders.to_partial_orders, fun.linear_orders.forget, op.linear_orders.le/lt. Co-develop PartialOrders@0. The same point data may have different chosen orders.

## Version 1

Named natural, integer, rational and selected exact algebraic real order domains from Foundation/PowerSets obj.linear_orders.naturals/integers/rationals/reals. Exact order and strict comparison at their native points, including the admitted rational error bounds of approximations. Retain actual inclusions and selected order structure; do not impose this order on complex points.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
