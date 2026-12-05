# hausdorff topological commutative monoids — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** series.cas, RX09 successor terms and protected constant-one rejection, spike/calculus-series: actual finite truncations and selected summability. Depends on AdditiveCommutativeMonoids@0, Sets@6, Rings@3.

**Selected computation.** Use native Sage LazyPowerSeriesRing with callable coefficient; for the selected locally finite coefficient family the actual sum is constructed from coefficient sums and then truncated by the actual quotient map. SymPy sum/series provides closed-form analytic expressions on admitted real/complex summability domains. Neither a finite prefix nor success of a numerical convergence test constitutes a point of the summable-family subtype. Preserve actual summability admission and finite-support comparison; the projection to additive monoid is formal. See [Sage lazy series](https://doc.sagemath.org/html/en/reference/power_series/sage/rings/lazy_series.html).

## Choice of native realization

The coefficient map of the admitted summable family and the actual formal truncation use the selected lazy series. A finite-precision series or numerical convergence test in another library does not implement this exact object. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
