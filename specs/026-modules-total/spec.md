# Modules Total category implementation

Category: `cat.modules_total`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | TotalModules is the total of the selected module family: objects (R,M) with R∈Ob(Rings), M∈Ob(Mod_R). Projection:TotalModules⥤Rings sends (R,M)↦R and an actual total morphism to its base homomorphism q:R⟶S. Fibre inclusion is owned by Mod_R. | fun.modules.fibre_inclusion (source fibre); fun.modules.projection (source TotalModules). |
| @0 | Underlying:TotalModules⥤Sets and AdditiveGroup:TotalModules⥤AdditiveGroups act on actual total objects and morphisms, preserving the selected module and scalar map. | fun.modules.underlying, fun.modules.additive_group. Projection/underlying are explicit functors, not all structural edges. |
| @0 | For q:R⟶_Rings S, reindex(q):Mod_S⥤Mod_R is restriction of scalars. Its object action N↦q*N and map action h↦q*h retain q. The cartesian arrow (R,q*N)⟶_TotalModules(S,N) lies over q, with its actual mediators on the admitted commuting diagrams. | fun.modules.reindex and the actual fibration/cartesian data in Modules/CatalogueRegistration and IntegerResidueModules. Use the actual q and restricted map. |

## Version 0

Total family of modules over the selected scalar parents of Modules@0, with actual selected base-ring homomorphisms. Use fun.modules.fibre_inclusion, fun.modules.additive_group, fun.modules.underlying, fun.modules.projection and fun.modules.reindex, and the registered cartesian actions. The underlying and base projection are explicit functors, not arbitrary inheritance paths. Reindexing along q: Z -> Z/n restricts the actual regular module and its actual linear map, with scalar action r*x = q(r)*x. Return the selected cartesian arrow and its base q, not just a new carrier. Preserve full map equality and continued application.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
