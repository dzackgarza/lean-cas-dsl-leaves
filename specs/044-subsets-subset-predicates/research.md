# subsets subset predicates — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0 extensional equality, finite_sets inclusion/equality and actual inverse-map transports. Requires Core(Subobjects)@0 and power object.

**Selected computation.** Native Sage finite set equality/issubset, comparison in common actual ambient. For set_eq the selected predicate's true subset is the singleton of its defining extent; preserve actual ambient and singleton comparison when needed.

## Version 1

**Required use and dependencies.** ellipses/functions/spike polynomial-root supports and normalized primitive singleton, #7 equal/different affine images.

**Selected computation.** Use admitted symbolic set equalities and native exact polynomial/module subset comparison; the even-image equality via negation and odd-image separator are source-defined mathematical relations, not equality of printed functions. Preserve actual selected maps and hypotheses. No general symbolic equality decision.

## Choice of native realization

Subset equality is an actual predicate comparison in the common selected ambient, using the same finite-set or admitted symbolic predicate operations. Neither symbolic syntax equality nor matching cardinal supplies it. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
