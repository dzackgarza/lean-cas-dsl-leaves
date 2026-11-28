# Modules Total category implementation

Category: `cat.modules_total`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | fibreInclusion(R,M),fibreInclusion(R,f) into TotalModules is owned by Modules(R). projection(R,M) → R; projection(q,f) → q:R→S. | fun.modules.fibre_inclusion (source fibre); fun.modules.projection (source TotalModules). |
| @0 | underlying(R,M) → U(M); underlying(q,f) → actual set map; additiveGroup(R,M) → AdditiveGroups; additiveGroup(q,f) → actual additive map. | fun.modules.underlying, fun.modules.additive_group. Projection/underlying are explicit functors, not all structural edges. |
| @0 | reindex(q:R→S,N:Mod_S) → q* N:Mod_R; reindex(q,h:N→P) → q*h:q*N→q*P; cartesian(q,N) → selected arrow over q with retained source/target and mediator on compatible input. | fun.modules.reindex and the actual fibration/cartesian data in Modules/CatalogueRegistration and IntegerResidueModules. Use the actual q and restricted map. |

## Version 0

Total family of modules over the selected scalar parents of Modules@0, with actual selected base-ring homomorphisms. Use fun.modules.fibre_inclusion, fun.modules.additive_group, fun.modules.underlying, fun.modules.projection and fun.modules.reindex, and the registered cartesian actions. The underlying and base projection are explicit functors, not arbitrary inheritance paths. Reindexing along q: Z -> Z/n restricts the actual regular module and its actual linear map, with scalar action r*x = q(r)*x. Return the selected cartesian arrow and its base q, not just a new carrier. Preserve full map equality and continued application.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
