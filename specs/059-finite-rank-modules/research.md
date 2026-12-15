# finite rank modules — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** matrix/lattice rank and #7 actual free vs finite-torsion comparisons; selected finite-free property category at mathematical owner.

**Selected computation.** Use actual native finite free module and chosen finite basis comparison, or native PID Smith comparison on admitted finite presentations when Modules@1/2 is available. The formal property IsFiniteRank/FiniteRankModuleCat means finite free (existence of a finite basis index), not numerical finiteness of arbitrary Module.rank, finite generation or finite projective; reconcile the formal-library identifier to this finite-free meaning explicitly. Rank is the basis-index cardinal under invariant basis number, distinct from the finite natural observation; ℤ/2 has finite rank 0 but is not free, hence not an object. Use the actual based module as chosen lift only when requested; no independent backend.

## Choice of native realization

The finite-free predicate retains its actual basis and cardinal comparison on the admitted free locus; the selected presentation and frame operations implement those data. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
