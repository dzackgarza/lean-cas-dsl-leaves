# commutative monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** finite products over scalar/root sets in spike/finite-sets and composed.cas; integer gcd/divisibility in factorization and ideal-generators.

**Selected computation.** Use native multiplication/prod and unit in selected commutative parent; for principal ideals use the actual Ideal(ℤ) construction with native normalization (Ideals@0). Where polynomial divisibility gcd is needed, use p.gcd(q) on its declared domain (not an arbitrary identification of the generated ideal with a principal ideal). The finite commutative fold is distinct from a binary variadic convention.

## Choice of native realization

The finite multiplicative folds and selected polynomial divisibility use the same actual scalar and polynomial parents. Principal-generator gcd also requires the ideal comparison in Ideals. The concrete alternative implementations, input domains, native results and selection are compared in [020-rings research](../020-rings/research.md#comparative-selection-arithmetic-polynomials-and-coordinate-maps); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
