# Finite free rank property category

Category: `cat.finiterankmodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The actual predicate IsFiniteRank R M is freeness with a finite basis index, as defined at the formal owner. Its full subcategory has abstract linear maps and forgets to FreeModuleCat and Mod_R. It is not the locus of arbitrary modules with finite cardinal rank, nor all finitely generated modules. | Modules/Mathlib.IsFiniteRank, FiniteRankModuleCat. |
| @0 | At a selected ring with the admitted rank comparison (in particular ℤ and fields), rank is card of the basis index; choose a Fin(n)-indexed actual framing if requested, with inverse. Use the finite-cardinal observation for n and compare two selected frames using the actual Coord operations. | Core(Mod_R), BasedModule and Coord; actual rank theorem, not a second numerical rank. |

## Version 0

Finite free modules over the admitted commutative exact coefficient rings and their actual abstract linear maps. Recognize the finite-free locus on the admitted field and PID finite presentation domains; no claim that general projectives are free.
