# Indexed based modules

Category: `cat.based_module_indexed`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R commutative and I a selected index set, a based module is an actual isomorphism e:F_R(I)≅M (with its inverse). A morphism to e′:F_R(I)≅N is the linear map f:M→N satisfying f∘e=e′. Evaluate the basis family at free generators and its inverse on module points. | FOUNDATIONS §§13.10–13.11; actual BasedModule R I in Modules/TruncatedResolutions.lean. |
| @0 | Select such a point over a supplied free M on an admitted finite basis domain. Two selected frames e,e′ on M have change-of-coordinates isomorphism e′⁻¹∘e on the free source. Along an index bijection use the induced free-module comparison and actual inverse. | Actual framing classifier and FreeAugmentation.reindex. |
| @0 | Forget the chosen iso to the free-module property, to the actual epi FreeCover, and to the actual underlying module. Pass to Coord with arbitrary linear maps allowed; the original basis-preserving comparison is faithful, not full in general. | BasedModule.forget/toFreeModuleCat, basedModuleToFreeCover, Coord.fromBasedModule; declared family actions. |

## Version 0

Finite chosen index sets and finite free modules over ℚ, ℤ and the admitted commutative coefficient rings once their module domains are available. For a general infinite index the same mathematical definition applies, but no arbitrary basis-selection algorithm is part of this domain.
