# finite sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v1.cas and B0 refinement.finite_product_card: finite classifiers, finite graphs and finite products. Depends on Sets@0/1.

**Selected computation.** Reuse Sage FiniteEnumeratedSet on already distinct labeled points, Set and FiniteSetMaps; selected enumeration is a separate choice. Use native finite product/coproduct extent and the admitted actual Finite witness, not iteration as proof.

## Version 1

**Required use and dependencies.** RX04 square-bound admission and finite_sets.limit.pullback.card: actual finite extent and map through the classifier. Requires Sets@2 and LinearOrders@1.

**Selected computation.** Reuse the actual finite graph pullback and bounded IntegerRange construction of Sets@2, retain the legs and underlying subobject rather than reconstruct from the cardinal. FiniteToCountable is a formal action on that same object/map.
