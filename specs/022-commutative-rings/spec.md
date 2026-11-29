# Commutative Rings category implementation

Category: `cat.commutative_rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcommutative_rings-commutativerings) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [numbers.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/numbers.cas), [rx06-reindexing.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx06-reindexing.cas), [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas). Required closure: Actual integer/residue quotient and coefficient action, selected field refinement; [047-ideals-r](../047-ideals-r/spec.md)@0 and [023-fields](../023-fields/spec.md)@0.

**@1.** [polynomials.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/polynomials.cas), [rx07-f9-transport.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx07-f9-transport.cas). Required closure: R[x], monic quotient and selected F9 translation/inverse; [001-sets](../001-sets/spec.md)@3, [023-fields](../023-fields/spec.md)@1.

**@2.** [several_variables.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/several_variables.cas), [polynomials.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/polynomials.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual coefficient maps, multivariate degree/dimension and series inclusion; [020-rings](../020-rings/spec.md)@2/@3, [001-sets](../001-sets/spec.md)@4/@6.

**@3.** [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec). Required closure: Localization/fraction-field object and structure map → base change or principal-open map; [026-modules-total](../026-modules-total/spec.md)@1 and [036-schemes](../036-schemes/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℤ,ℚ,ZMod(n) as the selected CommRingCat objects; for R∈Ob(CommutativeRings), the initial ring map ℤ⟶_CommRing R. The functors CommutativeRings⥤Rings and CommutativeRings⥤CommutativeMonoids on objects and actual homomorphisms. | obj.commutative_rings.integers, obj.commutative_rings.rationals, obj.commutative_rings.integers_mod; mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring, fun.commutative_rings.multiplicative_commutative_monoid. |
| @0 | For R,S∈Ob(CommutativeRings), the actual commutative-ring morphism R⟶S has a function U(R)⟶U(S) preserving +,×,0,1. Arithmetic via the selected Rings functor. | Actual CommRingCat morphisms; no second arithmetic. |
| @0 | For R commutative, I↦R/I and quotient map, for φ:R→S mapping I into J the induced ring morphism R/I→S/J. Compute ideal-valued kernel, actual image and comparison R/ker φ≅im φ; extension/contraction and generated ideals at Ideals(R). For S a multiplicative subset, R[S⁻¹] with its actual map and universal factorization of maps sending S to units; initially ℤ localizations and fraction field ℚ. | Actual Ideal.Quotient, localization universal property and ring-pair category. |
| @0 | On the selected integer and residue examples use prime-element, prime-ideal and field predicates with the correct domains; the quotient comparison is the actual ring quotient. PID/UFD are different classifiers. | spike/arithmetic.cas; original category_examples_spec.sage; Ideals@0. |
| @1 | For R∈Ob(CommutativeRings), Polynomial R as a commutative-ring object, C:R⟶_CommRing Polynomial R, and variable point x:1⟶U(Polynomial R). For φ:R⟶_CommRing S, Polynomial.mapRingHom(φ):Polynomial R⟶_CommRing Polynomial S. | Actual commutative polynomial construction from Algebra/Polynomials and its coefficient maps; expose these commutative-ring objects/maps if absent. |
| @1 | For p∈U(Polynomial R), AdjoinRoot p∈Ob(CommutativeRings) is R[x]/(p), with quotient homomorphism Polynomial R⟶_CommRing AdjoinRoot p. For c∈U(R), the registered translation isomorphism AdjoinRoot p≅AdjoinRoot(Polynomial.taylor c p) in CommutativeRings, retaining both maps. | obj.commutative_rings.polynomial_quotient, cmp.polynomial_quotient.translation; require the actual quotient projection where not exposed. |
| @1 | The actual registered F9x,F9y and rational dual-number presentations as commutative-ring objects, and each selected presentation isomorphism (with inverse) in CommutativeRings. Their generator points and constants maps are the actual registered Sets maps. | obj.commutative_rings.f9_x, obj.commutative_rings.f9_y, cmp.f9.translation; obj.commutative_rings.rational_dual_x, obj.commutative_rings.rational_dual_y and actual registered comparison in ShiftedDualNumbers. Keep their constants maps via Sets. |
| @1 | Extend the same ring/monoid functors and whole map actions to these polynomial and quotient objects. | Same declared functors; do not identify two quotients by size. |
| @1 | Polynomial Euclidean quotient/remainder over a field with nonzero divisor is the reduction used in the selected monic quotient presentation. Factorization and root multiplicities use their selected coefficient ring and actual factorization data. | RX07 F9 translation; polynomials.cas; spike/polynomials.cas. |
| @1 | Polynomial quotients and algebraic field extension presentations retain the ideal and quotient projection, the generator class and normal form relative to the monic divisor. Map along actual coefficient/variable maps satisfying the relation, return its descent. Use residue ring and quotient field criteria on the actual ideals.  | AdjoinRoot, Ideal.Quotient and quotient descent. |
| @2 | ℝ,ℂ as the actual commutative-ring objects; actual ring morphisms ℚ⟶_CommRing ℝ, ℚ⟶_CommRing ℂ, ℝ⟶_CommRing ℂ. | obj.commutative_rings.reals, obj.commutative_rings.complexes; mor.commutative_rings.rational_real_coefficients, mor.commutative_rings.rational_complex_coefficients, mor.commutative_rings.real_complex_coefficients. |
| @2 | Extend polynomial and coefficient morphisms to the selected exact algebraic coefficient domains and multivariate polynomial rings. Retain the actual commutative-ring objects PowerSeries R and R[[t]]/(t^n), with selected variable/constant points, quotient and coefficientwise ring maps from Rings@3. | Use Rings@2/3 and the actual commutative-ring construction for each, not a commutative refinement of matrix rings. Register the missing commutative construction/map declarations where needed. |
| @2 | For the selected polynomial ring in finitely many variables, use the actual total-degree and Krull-dimension interfaces. Quotient and ideal membership for the later affine computations belong to the Ideals@1 and Algebras@1 dependencies, not a new general ring API. | several_variables.cas; #9 affine coordinate rings. |
| @2 | Use the actual series-quotient and coefficient-map comparison with Rings@3. Localization/fraction-field maps for the later research domains are the actual CommutativeRings@3 operations. | spike/calculus-series.cas; #7 and #9 localization. |
| @3 | For an admitted multiplicative subset S, retain R→S⁻¹R, the units of the images of S and its universal factorization. For a selected domain use its actual fraction field with the structure map, not equality of coordinate rings. Initial research domains are ℤ localized at a supplied nonzero integer, ℤ→ℚ, and selected polynomial principal opens; p-adic completion is a distinct selected topological construction. | #7 misc.sage ZZ.localize(5), ZZ.fraction_field(); #9 principal opens; lean-categories #102. |

## Version 0

For each selected R, use its actual ideal inclusion category and the regular-module image construction. The PID property is the full replete refinement of commutative rings with every ideal principal, not a chosen generator section. The selected family of ideal/presentation operations is specified at Ideals(R); ring quotient objects and quotient morphisms retain the actual ideal and ring homomorphism.

Integers, rationals and finite residue rings with actual commutative structure, integer coefficient maps and forgetful actions. NamedCommutativeRings: obj.commutative_rings.integers/integers_mod/rationals, mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring and multiplicative_commutative_monoid. Co-develop Rings@0 and the selected commutative monoids. Preserve the chosen quotient morphism.

## Version 1

Univariate polynomial algebras over the admitted exact Z/Q and residue coefficients, with actual constants/variable maps and selected changes of coefficients. Polynomials and PolynomialPresentations supply the declarations; their Sets-owned factorization and root maps retain admitted nonzero/monic hypotheses and complete outputs. Square matrix rings are not included as commutative parents.

## Version 2

The actual real and complex commutative rings at their supported exact algebraic point domains and their selected polynomial rings, including multivariate polynomial rings with their variable and coefficient maps. Use NamedCommutativeRings' rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients. Co-develop Rings@2 and Fields@2; preserve exact coefficients and induced maps into the chosen extension field. Extend to the formal power-series commutative ring/quotient parents of Rings@3 as required.

## Version 3

The #7 localization and #9 coordinate-ring dependencies use the specified exact localizations and fraction-field maps. The original local-field/completion requirements remain in the research recovery scope, not an implicit equality with a finite-precision p-adic implementation.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
