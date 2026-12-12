# finite sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v1.cas and B0 refinement.finite_product_card: finite classifiers, finite graphs, finite products and the original sets.cas finite pullback. Depends on Sets@0/1.

**Selected computation.** Reuse Sage FiniteEnumeratedSet on already distinct labeled points, Set and FiniteSetMaps; selected enumeration is a separate choice. Use native finite product/coproduct extent and the admitted actual Finite witness, not iteration as proof. Apply the selected forgetful functor to the actual cospan, invoke the Sets@1 native selected construction and create the finite cone via the accepted comparison. The admitted created cone exposes its source/image diagrams and both projections by public API, including for independently constructed cones. These are mathematical fields, not saved constructor inputs; a fresh Fin(n) inferred from cardinality supplies neither cone nor comparison.

## Version 1

**Required use and dependencies.** RX04 square-bound admission: actual finite integer extent and map through the classifier. Requires Sets@2 and LinearOrders@1.

**Selected computation.** Reuse the bounded IntegerRange construction of Sets@2 and retain the underlying subobject and finite witness rather than reconstruct from the cardinal. FiniteToCountable is a formal action on that same object/map.

## Choice of native realization

The finite witness and graph refer to the actual extent and enumeration. A separate finite-set skeleton would add a label comparison at each image/product continuation. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-engine-selection); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
