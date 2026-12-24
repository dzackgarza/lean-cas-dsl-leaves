# Finite-rank coordinatized modules

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.coord`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The fibre Coord(R,Fin(n)) is the actual finite specialization of IndexedCoord. For selected frames of ranks m,n on source M and target N, the actual linear Hom module Hom_R(M,N) is linearly isomorphic to the matrix module Mat_{n×m}(R) (n target rows, m source columns); its underlying-set comparison gives matrix points; at fixed rank these are morphisms of the Coord fibre. | Actual Coord R (Fin n); FOUNDATIONS Corollary 74.5. |
| @0 | Use matrix multiplication for composition with matching selected intermediate frame, identity for endomorphism identity and actual basis comparison if the intermediate frames differ. For A=[f] in frames of M,N changed by B_M,B_N, retain comparison maps and A′=B_N⁻¹ A B_M; rank on its declared domain is invariant. Invertible matrix points represent actual isomorphisms with both maps. Square coordinate matrices have their own determinant/trace; intrinsic determinant/trace of finite locally free constant-rank endomorphisms are defined independently of a frame; computing their scalars by a coordinate matrix requires a common frame or its actual comparison (locally with descent if needed). For equal-rank finite locally free M,N the intrinsic map is ∧^n f:det M→det N; a scalar depends on the line trivializations unless the endpoints and frame comparisons identify them. For id_ℚ with source basis 1 and target basis 2 the matrix is [1/2] though intrinsic det and trace are 1. | Modules@0, Arrows(Mod_R), actual coordinate equivalence. |

## Version 0

All finite-coordinate domains of IndexedCoord@0. Matrices are representations of the actual maps relative to two frames, including rectangular and zero-dimensional cases.
