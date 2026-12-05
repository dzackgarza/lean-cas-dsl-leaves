# arrows sets — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-maps-v0, sets.cas pullback, RX02 selected map actions and inverse compositions. Requires Sets@0/2.

**Selected computation.** Arrow object is the actual f, square is pair of actual finite maps; compute equality/composition using FiniteSetMaps and selected native map action. For selected image or pullback use Sets@1/2 native routines and actual square. No extra engine for Arrow construction; formal functor action on arrows reuses the original endpoint/action maps.

## Choice of native realization

An arrow in the admitted finite graph domain is the same actual selected FiniteSetMaps map. Its commutative-square continuations need those domains and codomains, not another generic map syntax. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-engine-selection); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
