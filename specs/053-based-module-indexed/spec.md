# Indexed based modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.based_module_indexed`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For every ring R (left modules; R need not be commutative) and I a selected index set, a based module is an actual isomorphism e:F_R(I)≅M (with its inverse). A morphism to e′:F_R(I)≅N is the linear map f:M→N satisfying f∘e=e′. Evaluate the basis family at free generators and its inverse on module points. | FOUNDATIONS §§13.10–13.11; actual BasedModule R I in Modules/TruncatedResolutions.lean. |
| @0 | Select such a point over a supplied free M on an admitted finite basis domain. Two selected frames e,e′ on M have change-of-coordinates isomorphism e′⁻¹∘e on the free source. Along an index bijection use the induced free-module comparison and actual inverse. | Actual framing classifier and FreeAugmentation.reindex. |
| @0 | Forget the chosen iso to the free-module property, to the actual epi FreeCover, and to the actual underlying module. Pass to Coord with arbitrary linear maps allowed; the original basis-preserving comparison is faithful, not full in general. | BasedModule.forget/toFreeModuleCat, basedModuleToFreeCover, Coord.fromBasedModule; declared family actions. |

## Version 0

Finite chosen index sets and finite free modules over ℚ, ℤ and the admitted commutative coefficient rings once their module domains are available. For a general infinite index the same mathematical definition applies, but no arbitrary basis-selection algorithm is part of this domain.
