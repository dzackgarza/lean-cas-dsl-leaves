# cardinalities — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Consumes the actual finite/ℵ₀ cardinal values in cardinality and rank workloads; the ordered comparison with finite natural points follows the actual cardinal order, not a host integer cast. Depends on Cardinals@0/1.

**Selected computation.** For finite values use exact integer comparison; for named finite/ℵ₀/continuum comparisons use the declared cardinal inequalities (Cantor for the last), with actual inequality arrow admission. Neither Sage nor SymPy supplies an unrestricted cardinal order decision. No engine needed for a checked formal inequality.

## Choice of native realization

The comparison is the observation of the same finite or named infinite cardinal; order arithmetic cannot select a new representation that identifies distinct infinite cardinals. The concrete alternative implementations, input domains, native results and selection are compared in [003-cardinals research](../003-cardinals/research.md#comparative-selection-cardinal-versus-enumeration); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
