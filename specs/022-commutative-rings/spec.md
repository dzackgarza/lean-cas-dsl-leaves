# Commutative Rings category implementation

Category: `cat.commutative_rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℤ,ℚ,ZMod(n) as the selected CommRingCat objects; for R∈Ob(CommutativeRings), the initial ring map ℤ⟶_CommRing R. The functors CommutativeRings⥤Rings and CommutativeRings⥤CommutativeMonoids on objects and actual homomorphisms. | obj.commutative_rings.integers, obj.commutative_rings.rationals, obj.commutative_rings.integers_mod; mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring, fun.commutative_rings.multiplicative_commutative_monoid. |
| @0 | For R,S∈Ob(CommutativeRings), the actual commutative-ring morphism R⟶S has a function U(R)⟶U(S) preserving +,×,0,1. Arithmetic via the selected Rings functor. | Actual CommRingCat morphisms; no second arithmetic. |
| @1 | For R∈Ob(CommutativeRings), Polynomial R as a commutative-ring object, C:R⟶_CommRing Polynomial R, and variable point x:1⟶U(Polynomial R). For φ:R⟶_CommRing S, Polynomial.mapRingHom(φ):Polynomial R⟶_CommRing Polynomial S. | Actual commutative polynomial construction from Algebra/Polynomials and its coefficient maps; expose these commutative-ring objects/maps if absent. |
| @1 | For p∈U(Polynomial R), AdjoinRoot p∈Ob(CommutativeRings) is R[x]/(p), with quotient homomorphism Polynomial R⟶_CommRing AdjoinRoot p. For c∈U(R), the registered translation isomorphism AdjoinRoot p≅AdjoinRoot(Polynomial.taylor c p) in CommutativeRings, retaining both maps. | obj.commutative_rings.polynomial_quotient, cmp.polynomial_quotient.translation; require the actual quotient projection where not exposed. |
| @1 | The actual registered F9x,F9y and rational dual-number presentations as commutative-ring objects, and each selected presentation isomorphism (with inverse) in CommutativeRings. Their generator points and constants maps are the actual registered Sets maps. | obj.commutative_rings.f9_x, obj.commutative_rings.f9_y, cmp.f9.translation; obj.commutative_rings.rational_dual_x, obj.commutative_rings.rational_dual_y and actual registered comparison in ShiftedDualNumbers. Keep their constants maps via Sets. |
| @1 | Extend the same ring/monoid functors and whole map actions to these polynomial and quotient objects. | Same declared functors; do not identify two quotients by size. |
| @2 | ℝ,ℂ as the actual commutative-ring objects; actual ring morphisms ℚ⟶_CommRing ℝ, ℚ⟶_CommRing ℂ, ℝ⟶_CommRing ℂ. | obj.commutative_rings.reals, obj.commutative_rings.complexes; mor.commutative_rings.rational_real_coefficients, mor.commutative_rings.rational_complex_coefficients, mor.commutative_rings.real_complex_coefficients. |
| @2 | Extend polynomial and coefficient morphisms to the selected exact algebraic coefficient domains and multivariate polynomial rings. Retain the actual commutative-ring objects PowerSeries R and R[[t]]/(t^n), with selected variable/constant points, quotient and coefficientwise ring maps from Rings@3. | Use Rings@2/3 and the actual commutative-ring construction for each, not a commutative refinement of matrix rings. Register the missing commutative construction/map declarations where needed. |

## Version 0

For each selected R, use its actual ideal inclusion category and the regular-module image construction. The PID property is the full replete refinement of commutative rings with every ideal principal, not a chosen generator section. The selected family of ideal/presentation operations is specified at Ideals(R); ring quotient objects and quotient morphisms retain the actual ideal and ring homomorphism.

Integers, rationals and finite residue rings with actual commutative structure, integer coefficient maps and forgetful actions. NamedCommutativeRings: obj.commutative_rings.integers/integers_mod/rationals, mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring and multiplicative_commutative_monoid. Co-develop Rings@0 and the selected commutative monoids. Preserve the chosen quotient morphism.

## Version 1

Univariate polynomial algebras over the admitted exact Z/Q and residue coefficients, with actual constants/variable maps and selected changes of coefficients. Polynomials and PolynomialPresentations supply the declarations; their Sets-owned factorization and root maps retain admitted nonzero/monic hypotheses and complete outputs. Square matrix rings are not included as commutative parents.

## Version 2

The actual real and complex commutative rings at their supported exact algebraic point domains and their selected polynomial rings, including multivariate polynomial rings with their variable and coefficient maps. Use NamedCommutativeRings' rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients. Co-develop Rings@2 and Fields@2; preserve exact coefficients and induced maps into the chosen extension field. Extend to the formal power-series commutative ring/quotient parents of Rings@3 as required.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
