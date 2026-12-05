# free cover — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Finite Fin(n)-specialization of the preceding free cover; ideal-generators, linear map coordinate and image rank.

**Selected computation.** Reuse IndexedFreeCover@0 and actual finite-support comparison. Construct rectangular native matrix using images of the selected basis, not by inferring a matrix from rank; preserve actual linear map. Native Smith/kernel transformations supply comparison when integral.

## Version 1

**Required use and dependencies.** #7 actual presentation matrices, relation maps and compatible free lifts; #9 finite polynomial relations.

**Selected computation.** Reuse IndexedFreeCover@1 actual selected map and relation data, with explicit Fin(n) comparison. Sage Extensions presentation_matrix and selected free_resolution produce maps, The same Sage Extensions presentation and its Singular-backed morphisms supply the admitted exact polynomial domain at Modules@2. No duplicate finite-coordinate implementation.

## Choice of native realization

Finite-index specialization uses the same selected free-cover maps and coordinate comparison. There is no separate matrix-provider decision for the Fin(n) index specialization. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
