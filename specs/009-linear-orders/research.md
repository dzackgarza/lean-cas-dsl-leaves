# linear orders — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX01 ordinary/reverse Fin(5) and carrier equality; requires Sets@1, PartialOrders@0.

**Selected computation.** Use the explicit selected chain Poset and its dual or actual comparison on integer positions, keeping the label bijection. Sage FinitePoset.is_lequal/is_less_than implements the relation. Reversal of a chosen order is not reversing engine sort order on values.

## Version 1

**Required use and dependencies.** numbers.cas, factorization, spike exact-algebraic bounds and RX04.

**Selected computation.** Native ZZ, QQ, AA exact comparisons on their admitted domains, with actual scalar inclusions; see Sets@4 for certified interval bounds. Order properties/forget action are formal; no separate numeric engine.

## Choice of native realization

The finite linear order and its opposite are relations on the same selected carrier; use the actual native finite order and the exact scalar order at its selected parent. The concrete alternative implementations, input domains, native results and selection are compared in [008-partial-orders research](../008-partial-orders/research.md#comparative-selection-finite-relations-not-merely-sorted-labels); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
