# Indexed free covers: native implementation research

Reuse Sage/passagemath exact free modules and native linear maps on the actual selected scalar parent, index and coordinates. For finite S, the native linear map with columns a(s) evaluates the free extension on the chosen basis; its native image and the defining map produce the actual epi–mono factorization. For an ideal over the integers, the existing native ideal generators and linear-combination map give the actual free cover. Retain the chosen source, target, cover and inclusion rather than reconstruct a presentation from a cardinal or rank.

Use the [module research](../025-modules-r/research.md) and [ideal research](../047-ideals-r/research.md). Native coordinate data implement the actual mathematical map; they are not its definition. The formal comparisons come from Mathlib Finsupp.linearCombination, Finsupp.range_linearCombination and the existing FreeCover construction.

## Version-specific implementation choices

### Version 0

Use the finite-index exact Sage module/map and ideal routines. The index-to-basis identification, actual image and chosen cover are selected data in the declared interface; arbitrary higher or infinite free-cover computations are not required by this first finite domain.

### Version 1

Reuse the native exact module kernel/image and syzygy operations from Modules@1 and Ideals@1. Smith form is a PID operation, and polynomial module Gröbner operations require a selected monomial/module order.

## Mathematical basis of the API

Projectivity of the free source lifts f q through r. A free map A descends iff it takes ker q into ker r; two lifts descend to the same f iff their difference lands in ker r. This is FOUNDATIONS Theorem 74.3, giving the exact sequence of compatible lift modules. The fibre q⁻¹(y) is a torsor under ker q by subtraction, as in Modules@0. No inverse exists for a general epi cover.
