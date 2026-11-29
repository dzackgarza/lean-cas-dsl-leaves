# Partial Orders category implementation

Category: `cat.partial_orders`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), relation le:X×X⟶Ω with reflexivity, transitivity and antisymmetry, construct the corresponding PartOrd object P. For P,Q∈Ob(PartialOrders), monotone f:U(P)⟶U(Q) denotes the actual morphism P⟶_PartialOrders Q. Forget:PartialOrders⥤Sets. | PartOrd, fun.partial_orders.forget; required constructor/morphism exposure for explicitly supplied relation tables; formal laws. |
| @0 | For P∈Ob(PartialOrders), le_P:U(P)×U(P)⟶Ω is its selected partial-order relation. | op.partial_orders.le; finite selected relation, not host ordering. |
| @0 | For a finite family in P, upper/lower bounds are the subobjects defined by the corresponding universal inequalities. Join/meet is the unique least upper/greatest lower bound when it exists; decide existence and select that point. Minimal/maximal elements form the corresponding subsets, not a selected minimum/maximum. | Actual IsLUB/IsGLB predicates and selected point. |
| @0 | For finite P compute opposite order, inherited subposet, product order, intervals and principal lower/upper subsets. The Hasse relation is a<b with no strictly intermediate point; the order is its reflexive transitive closure. Select a linear extension of a finite poset on its same carrier, with monotone identity map from the original order. | PartOrd, OrderDual, actual selected linear extension. |
| @0 | For f:P→Q decide monotonicity and whether it reflects order; an order isomorphism has the actual monotone inverse, not just a bijection of carriers. | Actual monotone map/order embedding/equivalence classifiers. |
| @1 | Extend le_P and forgetful map actions to the partial orders obtained from the selected natural, integer, rational and real-algebraic linear-order domains. | Same declared partial-order comparison; use selected linear-order refinement and actual coefficient maps. |
| @1 | Extend finite bounds, intervals and comparisons to admitted exact ordered scalar domains; arbitrary infinite extrema require their declared existence hypotheses. | LinearOrders@1 and actual inherited order. |

## Version 0

Finite labeled carriers with supplied partial order relation, including the orders underlying FinOrder and ReverseFinOrder. Foundation/PowerSets: fun.partial_orders.forget and op.partial_orders.le; preserve actual order and monotone maps, not the engine's sort order. A selected reflexive/transitive/antisymmetric relation comes with its formal evidence.

## Version 1

Extend comparisons to the named ordered scalar carriers N, Z, Q and the selected real-algebraic points, via the declared linear-order-to-partial-order action. Use exact comparisons of native values at those domains; coefficient/inclusion maps retain their actual order action where the declaration demands it.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
