# Subobjects Modules R category implementation

Category: `cat.subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Finite-dimensional rational subspaces as actual submodules with their inclusion into the selected ambient module; spans of arbitrary finite families, exact kernel/image from actual linear maps and selected maps between subobjects. Use obj.subobjects_modules.span, fun.subobjects_modules.inclusion/domain/forget, and the actual kernel/image inclusion and factorization maps. Compare subobjects in their actual ambient (basis change need not change the subobject). Use exact subspace membership, rank through Core(Subobjects) and the selected carrier/subset action; retain actual defining maps.

## Version 1

Extend to the selected polynomial constants submodule and exact integral free-module subobjects, including the inclusions and kernel/image maps required by the formed/lattice constructions. Compare actual submodules via their selected inclusions; include the finite presented quotient maps and factorization/mediator actions when demanded. Do not replace an integral submodule with its rational span.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
