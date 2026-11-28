# Linear Orders category implementation

Category: `cat.linear_orders`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | finOrder(n) → Fin(n) with ordinary order; reverseFinOrder(n) → Fin(n) with opposite order. | obj.linear_orders.fin_ordinary, obj.linear_orders.fin_reverse. |
| @0 | linearOrder(X,le; partial-order and totality laws) → L; monotoneMap(L,K,f;monotone f) → Hom(L,K). | LinOrd; required general finite relation constructor only on admitted explicit tables. |
| @0 | le(L,x,y:U(L)) → Prop; lt(L,x,y) → Prop; toPartialOrder(L),toPartialOrder(f); forget(L),forget(f). | op.linear_orders.le, op.linear_orders.lt, fun.linear_orders.to_partial_orders, fun.linear_orders.forget; whole selected order and map. |
| @1 | orderNat(),orderInt(),orderRat(),orderReal() → LinearOrders; extend le,lt and both forget actions to their supported exact points. | obj.linear_orders.naturals, obj.linear_orders.integers, obj.linear_orders.rationals, obj.linear_orders.reals; exact rational/algebraic real comparisons. |

## Version 0

Ordinary and reversed Fin(n) for arbitrary admitted n, their actual selected relations, monotone maps and forgetful action. Foundation/FiniteOrders obj.linear_orders.fin_ordinary/fin_reverse and Foundation/PowerSets fun.linear_orders.to_partial_orders, fun.linear_orders.forget, op.linear_orders.le/lt. Co-develop PartialOrders@0. The same point data may have different chosen orders.

## Version 1

Named natural, integer, rational and selected exact algebraic real order domains from Foundation/PowerSets obj.linear_orders.naturals/integers/rationals/reals. Exact order and strict comparison at their native points, including the admitted rational error bounds of approximations. Retain actual inclusions and selected order structure; do not impose this order on complex points.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
