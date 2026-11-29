# Free-module property category

Category: `cat.freemodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Free_R is the full subcategory of Mod_R on Module.Free R M. Its forgetful functor is the actual inclusion, with arbitrary abstract linear maps between free objects; no selected basis required. The free module functor on a chosen set S lands here, with its adjunction and actual comparison to Mod_R. | Modules/Mathlib.FreeModuleCat; FOUNDATIONS §§13,73 and Addendum Free Objects §9. |
| @0 | On admitted finite presentations decide freeness and when true select an actual framing on request. Over a field every module is free; over ℤ and polynomial PIDs use the actual invariant-factor comparison (no nonzero nonunit torsion summands for a free finitely presented module). The frame and its two maps land in BasedModule, not the property classifier itself. | PID structure theorem and actual frame fibre; Core(Mod_R), IndexedBasedModule. |

## Version 0

Selected finite-dimensional field modules and finite free integer/commutative coefficient modules, with PID finite presentation recognition when Modules@1 is available. No general freeness decision for arbitrary polynomial-ring modules.
