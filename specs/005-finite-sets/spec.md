# Finite Sets category implementation

Category: `cat.finite_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Finite labeled extents of Sets@0/1, including empty extents, Fin(n) and finite products/coproducts, with selected finite witness. Use clf.sets.finite, its classifier forget, prop.is_finite, obj.finite_sets.fin and graph.finite_sets in Foundation/FiniteObjects and Finiteness. The finite graph data are the actual function, not an enumeration-dependent index function.

## Version 1

Extend to finite named domains and selected finite limit constructions of Sets@2, in particular pullbacks of finite graphs, with actual legs and selected mediators, and the registered integer square-bound extent with its finite witness and actual forgetting. The classifier uses mathematical evidence, not the success of a native enumeration.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
