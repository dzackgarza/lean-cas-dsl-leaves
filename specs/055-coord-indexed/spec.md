# Indexed coordinatized modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.coord_indexed`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | An object is a based module e:F_R(I)≅M; its morphisms are all abstract linear maps M→N, without a basis-preservation condition. Forget is fully faithful onto its essential image, with actual morphism identity; the basis-preserving category maps faithfully into it. | Actual Coord R I and Coord.forget/fromBasedModule in Modules/TruncatedResolutions. |
| @0 | For f:M→N between selected frames e_M,e_N, the coordinate representative is e_N⁻¹∘f∘e_M; the inverse construction sends a map A of the free sources to e_N∘A∘e_M⁻¹. These are inverse linear mapping-object comparisons. For different index fibres use the actual abstract Hom of Mod_R and this two-frame comparison, not a morphism in a fixed-index Coord fibre. | FOUNDATIONS §74.5 and actual selected free-source isomorphisms. |
| @0 | Composition and identity of abstract maps agree with composition and identity of the coordinate maps. For a change e′_M,e′_N of frames compute A′=(e′_N⁻¹e_N) A (e_M⁻¹e′_M), retaining both comparison maps. Pull a bilinear pairing through the two tensor factors of its actual frame; Gram transformation for a single basis follows from that map. | FOUNDATIONS §§21,74,78; actual tensor and coordinate comparisons. |

## Version 0

Finite chosen index sets and finite free modules at the scalar domains of Modules@0; extend the same operations to the free locus of its later coefficient domains. Abstract morphisms between different selected free ranks are compared in Mod_R.
