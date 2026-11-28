# Cardinalities category implementation

Category: `cat.cardinalities`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | le(κ,λ:Cardinal) → Prop on finite/ℵ₀ inputs; arrow(κ,λ;κ≤λ) → Hom_Cardinalities(κ,λ), including identity and composition of admitted inequality arrows. | Foundation/Cardinality: actual preorder category on Cardinal; cardinalities_hom_iff. Require typed decided comparison where computation is demanded; a true computed Boolean is not itself a proof of an inequality. |
| @0 | Equal cardinal values compare by their actual denotations; an equality arrow from Cardinals maps to the corresponding order arrow. | fun.cardinals.to_cardinalities is Cardinals-owned; no duplicate ordering based on wire tags. |

## Version 0

Use Foundation/Cardinality: the thin category on Cardinal with an arrow k -> l precisely when k <= l. The functor fun.cardinals.to_cardinalities maps discrete cardinal objects/equality arrows to that order. On finite values and aleph0, compute the declared comparison where demanded and retain the actual selected inequality arrow. The formal category and its equality/order evidence do not come from an engine infinity sentinel.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
