# Commutative Rings category implementation

Category: `cat.commutative_rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | integerRing(),rationalRing(),residueRing(n) → CommutativeRings; integerCoefficients(R):ℤ→R; ring(R),ring(f) and multiplicativeCommMonoid(R),multiplicativeCommMonoid(f). | obj.commutative_rings.integers, obj.commutative_rings.rationals, obj.commutative_rings.integers_mod; mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring, fun.commutative_rings.multiplicative_commutative_monoid. |
| @0 | commutativeRingMap(R,S,f;ring-hom laws) → Hom(R,S). The selected arithmetic uses Rings@0 on the actual forgetful action. | Actual CommRingCat morphisms; no second arithmetic. |
| @1 | polynomial(R) → commutative ring R[x]; constants(R):R→R[x]; mapPolynomial(φ:R→S):R[x]→S[x]; variable(R) → R[x]. | Actual commutative polynomial construction from Algebra/Polynomials and its coefficient maps; expose these commutative-ring objects/maps if absent. |
| @1 | polynomialQuotient(R,p:R[x]) → AdjoinRoot(p)=R[x]/(p); quotientMap:R[x]→AdjoinRoot(p); translation(R,p,c:R) → AdjoinRoot(p)≅AdjoinRoot(Polynomial.taylor(c,p)), with both actual maps. | obj.commutative_rings.polynomial_quotient, cmp.polynomial_quotient.translation; require the actual quotient projection where not exposed. |
| @1 | F9x(),F9y() → selected quotient rings; F9translation() → F9x≅F9y with actual forward/backward generator images; corresponding shifted rational dual-number presentations and comparison. | obj.commutative_rings.f9_x, obj.commutative_rings.f9_y, cmp.f9.translation; obj.commutative_rings.rational_dual_x, obj.commutative_rings.rational_dual_y and actual registered comparison in ShiftedDualNumbers. Keep their constants maps via Sets. |
| @1 | Extend ring/monoid actions and actual map application to these polynomial and quotient presentations. | Same declared functors; do not identify two quotients by size. |
| @2 | realRing(),complexRing() → CommutativeRings; rationalReal:ℚ→ℝ, rationalComplex:ℚ→ℂ, realComplex:ℝ→ℂ. | obj.commutative_rings.reals, obj.commutative_rings.complexes; mor.commutative_rings.rational_real_coefficients, mor.commutative_rings.rational_complex_coefficients, mor.commutative_rings.real_complex_coefficients. |
| @2 | Extend polynomial and coefficient maps to exact algebraic coefficients; multivariate polynomial and formal series/series quotient parents, with actual variable/constant/quotient and coefficientwise maps. | Use Rings@2/3 and the actual commutative-ring construction for each, not a commutative refinement of matrix rings. Register the missing commutative construction/map declarations where needed. |

## Version 0

Integers, rationals and finite residue rings with actual commutative structure, integer coefficient maps and forgetful actions. NamedCommutativeRings: obj.commutative_rings.integers/integers_mod/rationals, mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring and multiplicative_commutative_monoid. Co-develop Rings@0 and the selected commutative monoids. Preserve the chosen quotient morphism.

## Version 1

Univariate polynomial algebras over the admitted exact Z/Q and residue coefficients, with actual constants/variable maps and selected changes of coefficients. Polynomials and PolynomialPresentations supply the declarations; their Sets-owned factorization and root maps retain admitted nonzero/monic hypotheses and complete outputs. Square matrix rings are not included as commutative parents.

## Version 2

The actual real and complex commutative rings at their supported exact algebraic point domains and their selected polynomial rings, including multivariate polynomial rings with their variable and coefficient maps. Use NamedCommutativeRings' rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients. Co-develop Rings@2 and Fields@2; preserve exact coefficients and induced maps into the chosen extension field. Extend to the formal power-series commutative ring/quotient parents of Rings@3 as required.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
