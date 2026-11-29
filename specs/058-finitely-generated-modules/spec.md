# Finitely generated module property category

Category: `cat.finitelygeneratedmodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The actual full subcategory on Module.Finite R M, with all abstract linear maps. Finite generation is the existence of an epi F_R(S)↠M with S finite; choose such an actual cover on request, retaining its index and generating map. Finite generation is not freeness or finite cardinality of U(M). | Modules/Mathlib.FinitelyGeneratedModuleCat; FOUNDATIONS §§73–75. |
| @0 | For finite generated input families, sum and image carry actual finite generating families through their maps; quotients retain projected generators. For submodules over the selected Noetherian rings, compute finite relation/generating presentations through the admitted module operations, not by asserting finite generation over every ring. | Actual finite free covers and module image/quotient; Noetherian hypothesis and Modules@1. |

## Version 0

Finite free and named finite residue modules initially; finitely presented ℤ and exact finite-variable polynomial-ring modules when Modules@1 is available. Use actual generated subobject and quotient outputs.
