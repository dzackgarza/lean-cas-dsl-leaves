# Finite free rank property category

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.finiterankmodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The public property is finite free rank (finite free modules): the formal predicate IsFiniteRank R M means freeness with a finite basis index, i.e. M is free on some finite index, and its full subcategory FiniteRankModuleCat forgets to FreeModuleCat and Mod_R. The identifier IsFiniteRank/FiniteRankModuleCat and leaf key cat.finiterankmodules denote this finite-free property; they are not the general property "finite cardinal module rank", not finite generation, and not finite projective. Explicit correspondence: IsFiniteRank R M ↔ ∃ n, Nonempty (Basis (Fin n) R M). The definition applies to left modules over every ring R, commutative or not. The number n is determined by M when R has the invariant basis number property, in particular when R≠0 is commutative; over the zero ring every module is zero and free on every index set, so n is not determined. For example ℤ/2 has finite intrinsic ℤ-rank 0 and is not free, hence not an object; ℤ is free of finite rank 1 and is an object; ℤ⊕ℤ/4 has rank 1 but is not free; ℚ as a ℤ-module has rank 1 and is neither free nor finitely generated, hence not an object. | Modules/Mathlib.IsFiniteRank, FiniteRankModuleCat; formal convention and explicit correspondence to finite free modules; not arbitrary finite-rank or finitely generated modules. |
| @0 | At a selected ring with the admitted rank comparison (in particular ℤ and fields), rank is card of the basis index under invariant basis number and the basis-index theorem; choose a Fin(n)-indexed actual framing if requested, with inverse. The finite natural-cardinal observation of n is distinct from the cardinal rank, and two selected frames compare using the actual Coord operations. | Core(Mod_R), BasedModule and Coord; formal rank theorem and basis-index/finite-cardinal comparisons, not a second numerical rank. |

## Version 0

Finite free modules — modules admitting a finite basis index — over the admitted commutative exact coefficient rings and their actual abstract linear maps. Recognize this finite-free locus on the admitted field and PID finite presentation domains; the category is not general finite-cardinal-rank or finite-projective modules, and no claim that general projectives are free. The formal identifier `IsFiniteRank`/`FiniteRankModuleCat` is the pinned name of the finite-free property recorded above, not an assertion of the general finite-rank property; the formal owner's row [059-finite-rank-modules-A01](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md#059-finite-rank-modules-a01) fixes its rename to `IsFiniteFree`/`FiniteFreeModuleCat` with no alias, and this specification takes the published names when it adopts that publication. A module such as ℤ/2 with finite rank is excluded unless it is free.
