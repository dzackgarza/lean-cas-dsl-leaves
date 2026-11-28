# Hausdorff Topological Commutative Monoids category implementation

Category: `cat.hausdorff_topological_commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For commutative R, PowerSeries R with its declared t-adic additive topology is the actual HausdorffTopologicalCommutativeMonoids object. The functor to AdditiveCommutativeMonoids acts on it and the actual declared maps. | obj.hausdorff_topological_monoids.power_series, fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid. |
| @0 | For Y in this topological category and I∈Ob(Sets), summableFamilies(Y,I)={f:I→U(Y):Summable f} is the declared Sets object. The corresponding sum maps to U(Y) are the Sets-owned binders at their actual scalar/series specializations. The summability proposition is an admission condition, not an engine convergence flag. | obj.sets.summable_families, bind.sets.real_series, bind.sets.complex_series, bind.sets.power_series_sum. Summability is a mathematical domain hypothesis; no backend success implies it. |

## Version 0

The actual additive Hausdorff topological monoids of the admitted real/complex scalar and formal power-series domains. Use fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid and obj.hausdorff_topological_monoids.power_series (Algebra/Series). Summable families carry their actual index object and independent summability evidence. The finite-demand coefficient computations of the power-series sum use the actual declared summability and coefficient interfaces; preserve the full successor family and reject the constant-one nonsummable family before dispatch. Co-develop Rings@3 and Sets@6, not a separate numeric convergence oracle.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
