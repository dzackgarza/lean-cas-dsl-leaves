# partial orders — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX01: two actual orders on the same finite carrier, and selected monotone maps. Requires Sets@1 and LinearOrders@0.

**Selected computation.** Use Sage Poset((points,relations), facade=True) with admitted relation data, is_lequal and is_less_than ([manual](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html)). Do not replace selected relation by Python sort. GAP Digraphs/M2 Posets can represent the same finite order but add no needed operation for these comparisons.

## Version 1

**Required use and dependencies.** numbers.cas, factorization.cas, RX04 integer bound and spike approximation inequalities.

**Selected computation.** Use the actual ZZ/QQ/AA comparison at the selected order; preserve underlying map and relation. No generic extremum search is required.

## Comparative selection: finite relations, not merely sorted labels

RX01 fixes two orders on the same finite carrier and actual monotone maps; the scalar extensions need the specified integer/rational/algebraic comparison, including the strict versus weak inequality. A representation that just sorts the elements does not encode an arbitrary partial order.

* [Sage finite posets](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html) provide native construction from a carrier/relation, is_lequal, is_less_than and the dual order. Facade elements retain the same labeled finite set used by the selected Set and finite-map operations. This directly realizes the RX01 relation and selected opposite/linear order comparisons.
* [GAP Digraphs](https://digraphs.github.io/Digraphs/doc/chap6_mj.html) supplies finite directed graph relations/reachability and transitive closure, suitable for a finite order via its actual relation. GAP ordering objects and [Macaulay2 Posets](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Posets/html/index.html) supply genuine finite poset alternatives. [Oscar posets](https://github.com/oscar-system/Oscar.jl/blob/v1.8.2/docs/src/Combinatorics/posets.md) have their own native order representation. They would require the same actual label correspondence and converting existing finite-map and scalar continuations; the present order questions do not need additional combinatorial algorithms from them.
* Catlab's finite diagram machinery is useful for a diagram of actual finite relations/sets, not a substitute for preserving the selected order relation. SymPy/Symox relational and Boolean expressions and Symplex BoolEx can represent predicates, but their simplification or native expression ordering is not an arbitrary finite-order model. Sagebrush supplies exact scalar/finite-set arithmetic but the inspected interface does not establish the actual arbitrary finite-order comparisons. Native ZZ/QQ/AA comparisons, or the corresponding exact arithmetic kernels in Nemo, FLINT/PARI and these libraries, can implement the scalar observations; approximate numerical comparisons alone do not decide the required exact equality.

Retain Sage's actual labeled relation for the initial finite domain, with the selected monotone map acting on those elements. For the later scalar order use the native comparisons of the selected exact parent; the algebraic enclosure and embedding decisions are in Fields research. No additional poset library or graph-reachability implementation is required for these continuations.
