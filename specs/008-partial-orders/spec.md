# Partial Orders category implementation

Category: `cat.partial_orders`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | partialOrder(X,le:X×X→Prop; reflexive,transitive,antisymmetric) → P; monotoneMap(P,Q,f; monotone f) → Hom(P,Q); forget(P),forget(f) → actual carrier and map. | PartOrd, fun.partial_orders.forget; required constructor/morphism exposure for explicitly supplied relation tables; formal laws. |
| @0 | le(P,x,y:U(P)) → Prop. | op.partial_orders.le; finite selected relation, not host ordering. |
| @1 | Extend le and actual ordered maps/forget action to named N,Z,Q and supported exact real-algebraic order presentations. | Same declared partial-order comparison; use selected linear-order refinement and actual coefficient maps. |

## Version 0

Finite labeled carriers with supplied partial order relation, including the orders underlying FinOrder and ReverseFinOrder. Foundation/PowerSets: fun.partial_orders.forget and op.partial_orders.le; preserve actual order and monotone maps, not the engine's sort order. A selected reflexive/transitive/antisymmetric relation comes with its formal evidence.

## Version 1

Extend comparisons to the named ordered scalar carriers N, Z, Q and the selected real-algebraic points, via the declared linear-order-to-partial-order action. Use exact comparisons of native values at those domains; coefficient/inclusion maps retain their actual order action where the declaration demands it.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
