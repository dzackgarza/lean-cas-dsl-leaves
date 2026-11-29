# additive commutative monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike finite sums over roots, vector sums and successor series: unordered finite-family addition with empty zero. Depends on AdditiveMonoids@0 and Sets@3/6.

**Selected computation.** Use native sum of a finite indexed family at its selected parent and zero(), or the exact Sage coefficient fold at the formal series domain. Keep support and multiset multiplicity distinct; no arbitrary infinite enumeration. The commutativity refinement and functor actions are formal.
