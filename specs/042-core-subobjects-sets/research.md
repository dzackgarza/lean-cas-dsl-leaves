# core subobjects sets — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0 membership/extensional equality and sets-maps-v0 actual core actions. Requires Subobjects(Sets)@0.

**Selected computation.** Use native finite Set and FiniteSetMaps for selected ambient/domain inverse squares. Image under the actual ambient bijection by applying it to selected elements; inverse is actual inverse graph. Predicate transport is composition with this inverse.

## Version 1

**Required use and dependencies.** RX02 actual core two-subset action and named/symbolic domain predicate transport of Sets@4/5.

**Selected computation.** Use the same actual selected native isomorphisms and inverse map, with symbolic subset representations on admitted domains. For #7 even-image comparison use the actual negation map and actual ambient inclusion. Not an arbitrary infinite isomorphism search.
