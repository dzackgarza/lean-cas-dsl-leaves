# core sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0.cas and sets-maps-v0.cas require the supplied actual inverse maps and cardinality. Depends on Sets@0 and Cardinals@0.

**Selected computation.** Use the same Sage Set and FiniteSetMaps values; apply supplied inverse graphs and compare their composites on the whole finite domain. For e:X≅Y and d:Y≅Z, use the [native finite-map composition](../001-sets/research.md#version-0) with their actual labeled domain and codomain, constructing d∘e in FiniteSetMaps(X,Z) and e⁻¹∘d⁻¹ in FiniteSetMaps(Z,X) via the corresponding callable compositions. The inverse equations follow from associativity and the two supplied inverse laws for each map. For e,e′ with the same endpoints, (e′e⁻¹)e=e′=e(e⁻¹e′); uniqueness follows by composing with e⁻¹ on the appropriate side. These are ordinary core endomorphisms at @0, not native automorphism group points until @1. Consume the declared inverse-admission evidence and retain both supplied maps; equal sizes or the first previously stored map at those endpoints cannot establish that evidence. No search for an unrelated bijection. Count using cardinality(); the equality arrow in the discrete category is formal.

## Version 1

**Required use and dependencies.** RX02: actual fin reversal presentation, both directions, TwoSubsets image map, composition and identities. Depends on Sets@1/2 and Subobjects(Sets)@1.

**Selected computation.** Use Subsets(S,2), FiniteSetMaps and the actual direct-image map A↦Set(e(x) for x in A). Existing sage_fin_rev.py and sage_power_set.py supply the relevant reversal and cardinal computations. Retain the chosen isomorphism, not merely its cardinal. For finite Aut, reuse the selected GAP permutation groups and generator-image homomorphisms of [Groups](../013-groups/research.md) and the actual label comparisons in [pointed-core research](../063-core-pointed-sets/research.md). Transport a permutation along e by conjugation in the labeled carriers, not by identifying equal-order symmetric groups. The finite Aut action is needed for the stabilizer ambient cell at this version; End and the units comparison remain @2.

## Version 2

**Required use and dependencies.** sets.cas and spike/enumeration.cas countable polynomial/vector carriers; RX03 actual automorphism action and declared Aut/End comparisons. The named cardinal action requires Sets@2 and Cardinals@1; the Aut/End comparison requires Groups/Monoids@0 and the polynomial/vector domains require Sets@3. Develop the named cardinal action first with the actual product and its declared cardinal arithmetic, without constructing a ranking or an End/Aut object.

**Selected computation.** Use native parent cardinality plus the actual finite/countable formal interpretation; for supplied automorphisms use their actual forward/inverse maps and compose them by the declared conjugation. FiniteSetMaps(X) supplies actual endomaps and composition. A finite symmetric group supplies invertible maps via its chosen label bijection. No enumeration of infinite End.

## Choice of native realization

The supplied isomorphism is two actual finite maps on the selected labeled sets; the two inverse equations and induced subset images use the same native map and extent representations, not a cardinal-only group representation. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-engine-selection); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
