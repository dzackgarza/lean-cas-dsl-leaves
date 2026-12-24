# Finite-rank coordinatized modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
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
| @0 | The fibre Coord(R,Fin(n)) is the actual finite specialization of IndexedCoord. For selected frames of ranks m,n, the abstract Hom_R(M,N) is a first-class mapping object (not identified with a matrix); the selected frames induce an actual linear equivalence/comparison Hom_R(M,N)≃Mat_{m,n}(R) with both maps, inverse and defining equations. Matrices are indexed arrays/objects of the matrix functor, not arrows of the auxiliary category of standard free modules; representability/comparison is a theorem with actual maps, and a merely chosen generating family is not a basis. | Actual Coord R (Fin n); actual Hom object and frame comparison; FOUNDATIONS Corollary 74.5 and formal matrix/module comparison. |
| @0 | For a selected linear map f:M→N and independent source frame B_M of rank m and target frame B_N of rank n, the coordinate matrix A=e_N^{-1} f e_M represents f in those frames; changing frames acts by A↦B_N^{-1} A B_M, not necessarily conjugation. Composition uses matrix multiplication only when the two maps share the selected intermediate frame; if the intermediate frames differ insert the actual basis-change comparison matrix. Invertible matrix points represent actual isomorphisms with both maps, and rank of the actual linear map (equivalently matrix rank under invertible row/column changes on the declared domain) is intrinsic to the arrow. Determinant, trace and characteristic polynomial of a square matrix are legitimate matrix-object constructions, not automatically intrinsic invariants of an abstract map: intrinsic determinant of an endomorphism is the induced action on the top exterior line (or determinant-line map det M→det N for equal-rank finite locally free maps with specified trivializations), trace is the evaluation/coevaluation scalar of an endomorphism, and charpoly is det(t id−f)∈R[t] of an endomorphism on a finite projective/free constant-rank module; each comparison requires matching frames, and for f=id_ℚ with source basis 1 and target basis 2 the coordinate matrix [1/2] has determinant/trace 1/2 rather than intrinsic 1. | Modules@0, Arrows(Mod_R), actual coordinate equivalence and independent frame actions; formal determinant-line/trace/charpoly hypotheses and matrix comparisons. |

## Version 0

All finite-coordinate domains of IndexedCoord@0. Matrices are representations of the actual maps relative to two independently selected frames, including rectangular and zero-dimensional cases; the coordinate comparison is not the definition of a hom, and independent source/target frame changes act by A↦B_N^{-1}A B_M. Matrix determinant/trace/charpoly and intrinsic endomorphism determinant/trace/charpoly are compared only on their respective hypotheses, and rank is the cardinal rank of the actual linear map.
