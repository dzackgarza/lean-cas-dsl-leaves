# additive semigroups — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 additive left-zero table; additive route of ring arithmetic.

**Selected computation.** Use Semigroups@0 native table and associativity/refinement with the selected additive role; nonempty ordered sums use actual repeated addition. Preserve the source relation and selected map; no semigroup multiplication from the ring's other role.

## Choice of native realization

The associative additive table uses the selected table operation and its admitted associative refinement, without introducing a semigroup presentation completion. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
