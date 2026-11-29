# semirings — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** numbers.cas and spike exact natural/residue arithmetic; RX05 ring-to-semiring comparison, finite sums/powers.

**Selected computation.** Use Sage NN and selected exact semiring/ring parents for numeral, +, *, power and actual map. GAP finite table provider only for the explicitly supplied operation table; no general finite semiring hom search requested. Integer prime and quotient observations use Sets/Ideals where needed. The nonnegative domain is the actual NN inclusion, not integer arithmetic without admission.

## Choice of native realization

The natural/residue arithmetic and its actual maps are the same exact parent computations; the semiring refinement supplies the mathematical domain rather than a new native representation. The concrete alternative implementations, input domains, native results and selection are compared in [020-rings research](../020-rings/research.md#comparative-selection-arithmetic-polynomials-and-coordinate-maps); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
