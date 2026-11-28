# Modules Total category implementation

Category: `cat.modules_total`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Total family of modules over the selected scalar parents of Modules@0, with actual selected base-ring homomorphisms. Use fun.modules.fibre_inclusion, fun.modules.additive_group, fun.modules.underlying, fun.modules.projection and fun.modules.reindex, and the registered cartesian actions. The underlying and base projection are explicit functors, not arbitrary inheritance paths. Reindexing along q: Z -> Z/n restricts the actual regular module and its actual linear map, with scalar action r*x = q(r)*x. Return the selected cartesian arrow and its base q, not just a new carrier. Preserve full map equality and continued application.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
