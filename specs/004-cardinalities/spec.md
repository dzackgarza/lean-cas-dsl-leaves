# Cardinalities category implementation

Category: `cat.cardinalities`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Use Foundation/Cardinality: the thin category on Cardinal with an arrow k -> l precisely when k <= l. The functor fun.cardinals.to_cardinalities maps discrete cardinal objects/equality arrows to that order. On finite values and aleph0, compute the declared comparison where demanded and retain the actual selected inequality arrow. The formal category and its equality/order evidence do not come from an engine infinity sentinel.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
