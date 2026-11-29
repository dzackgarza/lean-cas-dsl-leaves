# additive groups — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 additive inverse, RX05 two carrier routes, numbers and vector/module arithmetic.

**Selected computation.** Use the actual GAP group table with addition role; for integers/rationals/residues/vectors use Sage native negation and additive operations. The carrier comparisons are declared maps. The later integral abelian group invariant computations in #7 use Modules@2 over ZZ (see actual finite presentation research), not a duplicate finite-group computation.

## Choice of native realization

Actual additive group maps of supplied group tables reuse GAP; the scalar and module addition/inverse maps of the admitted additive groups reuse their selected native parents. A permutation group of the same order would not retain the additive carrier comparison. The concrete alternative implementations, input domains, native results and selection are compared in [013-groups research](../013-groups/research.md#comparative-selection-group-objects-maps-and-actions); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
