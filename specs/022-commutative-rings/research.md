# commutative rings — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** integer/rational/residue coefficient maps, RX05/RX06 and #7 integer quotient modules. Depends on Rings@0, Ideals@0.

**Selected computation.** Sage ZZ, QQ, Zmod, actual ring.hom and canonical_coerce only after selected formal map established. Ideal quotient via actual parent quotient and induced hom; retain the coefficient map used for restriction of scalars. Field property for prime residue uses the actual formal refinement and exact integer primality.

## Version 1

**Required use and dependencies.** polynomials, RX07 F9 translation and spike factorization; requires Rings@1 and Fields@1.

**Selected computation.** Use PolynomialRing, actual AdjoinRoot/quotient parents (Sage R.quotient(p,'a')), hom([image],target) with compatible coefficient map, actual inverse comparison by the specified generator images, p.factor() and roots. Reuse sage_presentations.py; equal field sizes do not determine the map. For integer polynomials factor unit/content separately via native Factorization.

## Version 2

**Required use and dependencies.** several_variables, exact algebraic coefficient and series inclusion computations; depends on Rings@2/3, Fields@2.

**Selected computation.** Use actual Sage multivariate parent and coefficient maps, native total_degree, Krull dimension from the formal polynomial-ring formula for the specified free algebra or the actual ideal dimension computation for later quotients. Reuse exact algebraic coefficient and lazy-series routines. Reuse the selected Sage/Singular ideal operations (Ideals@1) for deeper polynomial ideals; the alternative Oscar realization is compared there.

## Version 3

**Required use and dependencies.** #7 misc.sage/category_examples_spec and #9 localized affine coordinates. Needs actual fraction field/localization and base maps; see lean-categories#102.

**Selected computation.** Sage ZZ.fraction_field(), Localization of named commutative domains, actual ring.hom and numerator/denominator operations. Use Sage Zp/Qp only for specified finite-precision observations of completions, not an exact arbitrary p-adic equality. For prime localizations reuse the existing Oscar-backed prime_localization(base,prime) returning its parent and actual localization map; [bridge source](https://github.com/dzackgarza/sage-julia-bridge/blob/36393847c8e5f0ef8ddd23a5eba952a14967cdc1/src/sage_julia_bridge/localization.py#L338-L397) uses localization, quo, fraction_field and residue_field. The map/parent is already integrated. Arbitrary presented modules over that localization are not implied by those operations; see Modules@2. The selected normalization, valuation and residue map remain part of the mathematical question.

## Choice of native realization

Coefficient and quotient maps must retain the original native ring and chosen generators. The selected ideal and module relation implementations compose directly with these maps; the existing Oscar localization bridge supplies the localized parent and its actual map. The concrete alternative implementations, input domains, native results and selection are compared in [047-ideals-r research](../047-ideals-r/research.md#comparative-selection-ideals-chosen-generators-and-relation-lifts); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
