# Finite-rank coordinatized modules

Category: `cat.coord`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The fibre Coord(R,Fin(n)) is the actual finite specialization of IndexedCoord. For selected frames of ranks m,n, the abstract Hom_R(M,N) is linearly equivalent to the point object Mat_{m,n}(R) by the finite-free comparison; at fixed rank these are morphisms of the Coord fibre. | Actual Coord R (Fin n); FOUNDATIONS Corollary 74.5. |
| @0 | Use matrix multiplication for composition with matching selected intermediate frame, identity for endomorphism identity and actual basis comparison if the intermediate frames differ. Invertible matrix points represent actual isomorphisms with both maps; determinants/traces/rank are observations of the abstract maps via the specified comparison. | Modules@0, Arrows(Mod_R), actual coordinate equivalence. |

## Version 0

All finite-coordinate domains of IndexedCoord@0. Matrices are representations of the actual maps relative to two frames, including rectangular and zero-dimensional cases.
