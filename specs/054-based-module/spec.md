# Finite-rank based modules

Category: `cat.based_module`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | At n∈ℕ specialize IndexedBasedModule to I=Fin(n). The frame is e:F_R(Fin(n))≅M with selected finite-support comparison to R^n. Evaluate e and e⁻¹ and transport along selected basis permutations; use the actual basis-preserving hom e′∘e⁻¹ at fixed n. | Actual BasedModule R (Fin n), finite specialization of IndexedBasedModule. |
| @0 | The finite rank n observed via the selected basis is a point of ℕ; the intrinsic rank of M is the corresponding cardinal under the admitted rank hypothesis. Forget to FreeCover and the free-module property using the actual frame. | Core(Mod_R), finite-cardinal comparison, basedModuleToFreeCover. |

## Version 0

The finite-index specialization of IndexedBasedModule@0, including zero rank. The actual selected frame and coefficient ring remain attached.
