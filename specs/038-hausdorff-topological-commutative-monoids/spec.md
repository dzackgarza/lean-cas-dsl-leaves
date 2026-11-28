# Hausdorff Topological Commutative Monoids category implementation

Category: `cat.hausdorff_topological_commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

The actual additive Hausdorff topological monoids of the admitted real/complex scalar and formal power-series domains. Use fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid and obj.hausdorff_topological_monoids.power_series (Algebra/Series). Summable families carry their actual index object and independent summability evidence. The finite-demand coefficient computations of the power-series sum use the actual declared summability and coefficient interfaces; preserve the full successor family and reject the constant-one nonsummable family before dispatch. Co-develop Rings@3 and Sets@6, not a separate numeric convergence oracle.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
