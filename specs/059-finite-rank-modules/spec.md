# Finite free rank property category

Category: `cat.finiterankmodules`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The actual predicate IsFiniteRank R M is freeness with a finite basis index, as defined at the formal owner. Its full subcategory has abstract linear maps and forgets to FreeModuleCat and Mod_R. It is not the locus of arbitrary modules with finite cardinal rank, nor all finitely generated modules. | Modules/Mathlib.IsFiniteRank, FiniteRankModuleCat. |
| @0 | At a selected ring with the admitted rank comparison (in particular ℤ and fields), rank is card of the basis index; choose a Fin(n)-indexed actual framing if requested, with inverse. Use the finite-cardinal observation for n and compare two selected frames using the actual Coord operations. | Core(Mod_R), BasedModule and Coord; actual rank theorem, not a second numerical rank. |

## Version 0

Finite free modules over the admitted commutative exact coefficient rings and their actual abstract linear maps. Recognize the finite-free locus on the admitted field and PID finite presentation domains; no claim that general projectives are free.
