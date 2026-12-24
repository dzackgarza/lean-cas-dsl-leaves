# Finite-free module property category

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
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
| @0 | The mathematical category is the finite-free property locus: freeness with a finite basis index, as described by the existing formal IsFiniteRank R M predicate. The formal owner must justify this exact correspondence and reconcile the historical identifier FiniteRankModuleCat with the finite-free meaning; do not rename stable category/version IDs locally. Its full subcategory has abstract linear maps and forgets to FreeModuleCat and Mod_R. It is not the locus of arbitrary modules with finite cardinal rank (ℤ/2 has rank zero but is not free), nor all finitely generated or finite-projective modules. Recognizing the property does not itself choose a basis. | Modules/Mathlib.IsFiniteRank, FiniteRankModuleCat. |
| @0 | At a selected ring with the admitted rank comparison (in particular ℤ and fields), rank is card of the basis index; choose a Fin(n)-indexed actual framing if requested, with inverse. Use the finite-cardinal observation for n and compare two selected frames using the actual Coord operations. | Core(Mod_R), BasedModule and Coord; actual rank theorem, not a second numerical rank. |

## Version 0

Finite free modules over the admitted commutative exact coefficient rings and their actual abstract linear maps. Recognize the finite-free locus on the admitted field and PID finite presentation domains; no claim that general projectives are free.
