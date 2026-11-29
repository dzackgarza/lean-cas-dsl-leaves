# Free-module property category

Category: `cat.freemodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Free_R is the full subcategory of Mod_R on Module.Free R M. Its forgetful functor is the actual inclusion, with arbitrary abstract linear maps between free objects; no selected basis required. The free module functor on a chosen set S lands here, with its adjunction and actual comparison to Mod_R. | Modules/Mathlib.FreeModuleCat; FOUNDATIONS §§13,73 and Addendum Free Objects §9. |
| @0 | On admitted finite presentations decide freeness and when true select an actual framing on request. Over a field every module is free; over ℤ and polynomial PIDs use the actual invariant-factor comparison (no nonzero nonunit torsion summands for a free finitely presented module). The frame and its two maps land in BasedModule, not the property classifier itself. | PID structure theorem and actual frame fibre; Core(Mod_R), IndexedBasedModule. |

## Version 0

Selected finite-dimensional field modules and finite free integer/commutative coefficient modules, with PID finite presentation recognition when Modules@1 is available. No general freeness decision for arbitrary polynomial-ring modules.
