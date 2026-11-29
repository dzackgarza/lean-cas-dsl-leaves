# Indexed based modules

Category: `cat.based_module_indexed`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R commutative and I a selected index set, a based module is an actual isomorphism e:F_R(I)≅M (with its inverse). A morphism to e′:F_R(I)≅N is the linear map f:M→N satisfying f∘e=e′. Evaluate the basis family at free generators and its inverse on module points. | FOUNDATIONS §§13.10–13.11; actual BasedModule R I in Modules/TruncatedResolutions.lean. |
| @0 | Select such a point over a supplied free M on an admitted finite basis domain. Two selected frames e,e′ on M have change-of-coordinates isomorphism e′⁻¹∘e on the free source. Along an index bijection use the induced free-module comparison and actual inverse. | Actual framing classifier and FreeAugmentation.reindex. |
| @0 | Forget the chosen iso to the free-module property, to the actual epi FreeCover, and to the actual underlying module. Pass to Coord with arbitrary linear maps allowed; the original basis-preserving comparison is faithful, not full in general. | BasedModule.forget/toFreeModuleCat, basedModuleToFreeCover, Coord.fromBasedModule; declared family actions. |

## Version 0

Finite chosen index sets and finite free modules over ℚ, ℤ and the admitted commutative coefficient rings once their module domains are available. For a general infinite index the same mathematical definition applies, but no arbitrary basis-selection algorithm is part of this domain.
