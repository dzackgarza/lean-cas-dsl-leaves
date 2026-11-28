# Schemes Over Ring category implementation

Category: `cat.schemes_over_ring`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

The selected scheme over Spec(R) from an actual R-algebra of the preceding version. Use family.schemes_over_ring and obj.schemes_over.spec_polynomials/spec_mv_polynomials (Algebra/Schemes). Retain the selected map to Spec(R) induced by the actual coefficient map, not just the underlying scheme. These placements are formal unless a declared computation is demanded.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
