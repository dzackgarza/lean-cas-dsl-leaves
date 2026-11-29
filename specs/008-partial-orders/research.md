# partial orders — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX01: two actual orders on the same finite carrier, and selected monotone maps. Requires Sets@1 and LinearOrders@0.

**Selected computation.** Use Sage Poset((points,relations), facade=True) with admitted relation data, is_lequal and is_less_than ([manual](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html)). Do not replace selected relation by Python sort. GAP Digraphs/M2 Posets can represent the same finite order but add no needed operation for these comparisons.

## Version 1

**Required use and dependencies.** numbers.cas, factorization.cas, RX04 integer bound and spike approximation inequalities.

**Selected computation.** Use the actual ZZ/QQ/AA comparison at the selected order; preserve underlying map and relation. No generic extremum search is required.
