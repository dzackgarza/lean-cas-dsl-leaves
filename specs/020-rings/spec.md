# Rings category implementation

Category: `cat.rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | integers(),rationals(),residueRing(n:ℕ) → Rings; numeral(R,k:ℕ) → 1→U(R); signed integer numerals use negation of this selected map. Actual ZMod(n) including declared n=0 case. | obj.rings.integers, obj.rings.rationals, obj.rings.integers_mod, num.rings. |
| @0 | add(R,a,b),mul(R,a,b),neg(R,a),pow(R,a,n:ℕ) → U(R); zero(R),one(R) via selected numeral maps. | op.rings.add, op.rings.mul, op.rings.neg, op.rings.pow; num.rings. Subtraction is add with negation under the admitted agreement. |
| @0 | ringMap(R,S,f;preserves +,×,0,1) → Hom(R,S); apply(f,a:R) → S; composition and whole selected map equality on admitted coefficient/finite maps. | Actual ring-hom type; selected map constructors and generic application. Integer coefficient map at CommutativeRings. |
| @0 | multiplicativeMonoid(R),additiveGroup(R),additiveCommMonoid(R),semiring(R), and each induced map on f:R→S. | fun.rings.multiplicative_monoid, fun.rings.additive_group, fun.rings.additive_commutative_monoid, fun.rings.semiring; actual declared comparison/derivation cells (including cmp.rings.carrier). |
| @1 | polynomialRing(R:CommRing) → Rings on R[x]; matrixRing(n,R:CommRing) → Rings on Matₙ(R); coefficients/variable and actual map actions from admitted coefficient homomorphisms. | obj.rings.polynomials, obj.rings.matrices; selected formal polynomial constants/variable and matrix constructions. Matrix det/rank/etc remain Sets-owned. |
| @1 | Extend numeral,add,mul,neg,pow and ring map application/composition to the exact polynomial, matrix and selected polynomial-quotient domains (including F9 presentations via CommutativeRings@1). | Same operation IDs, actual coefficient/size parameters; unit inverse through Groups, division through Sets. |
| @2 | realRing(),complexRing() → Rings on ℝ,ℂ; mvPolynomialRing(R,n) → Rings on R[x₀,…,xₙ₋₁]; extend @0/1 operations to selected exact algebraic values and multivariate coefficient domains. | obj.rings.reals, obj.rings.complexes, obj.rings.mv_polynomials; same operations and actual coefficient maps. |
| @3 | powerSeriesRing(R) → Rings on R[[t]]; extend add/mul/neg/pow and numeral to admitted exact lazy representations. | obj.rings.power_series; retain coefficient function and selected variable/constant maps. |
| @3 | seriesQuotient(R,n) → Rings on R[[t]]/(tⁿ); quotientMap(R,n):R[[t]]→R[[t]]/(tⁿ); seriesMap(φ:R→S):R[[t]]→S[[t]]. | Required formal quotient/projection and induced coefficientwise ring map (commutative owner where appropriate); their actual forgetful actions give the Sets ports. Equality of truncated values uses the actual quotient. |

## Version 0

**exact scalar rings.**

Integers, rationals and ZMod(n), n > 0 (the actual ZMod(0) integer case where selected). Use obj.rings.integers/integers_mod/rationals, num.rings, op.rings.add/mul/pow/neg and the actual inherited operation derivations. Co-develop the relevant additive and multiplicative interfaces, semirings, and the selected ring carrier cells in NamedRings, ComputationDerivations, MonoidOperationAgreement and AdditiveOperations. Implement actual ring homomorphism actions, including the integer coefficient quotient. Retain the scalar parent and selected zero/unit; division belongs to its admitted units/field reading.

## Version 1

**finite algebraic parents.**

Integer/rational univariate polynomial rings and the required finite residue-coefficient polynomial rings; square matrices of arbitrary admitted finite size over rationals and residue rings. Use obj.rings.polynomials, obj.rings.matrices and the actual coefficient and variable maps. Return actual parent, polynomial coefficients, matrix dimensions and entries. The selected matrix ring need not be commutative. Co-develop the exact Sets morphisms and ordinary module linear-map interfaces. Include all prior required polynomial/matrix constructions as their stated coefficient domains extend.

## Version 2

**exact algebraic real/complex coefficient domains.**

Extend the ring interface to the actual real/complex objects in NumberSystems with supported exact algebraic point representations (not a claim to implement all real or complex values), polynomials with exact algebraic coefficients, and required multivariate polynomial parents. Preserve selected coefficient inclusions and their actual induced maps. Co-develop the corresponding CommutativeRings/Fields and Sets arithmetic/root/comprehension domains. Analytic expressions are separate admitted symbolic representations, not arbitrary precision floating replacements for exact algebraic values.

## Version 3

**formal series and quotients.**

The actual registered power-series rings over the selected integer, rational and real coefficient domains (Algebra/Calculus, Series and SuccessorSeries), with exact lazy coefficients, variable/constant maps and ring operations at the admitted representations. Establish the actual quotient by the ideal (t^n), its projection and the coefficientwise induced map along the admitted inclusions. Use the selected demanded coefficient and truncation interfaces of Sets@6, retaining the whole series and actual quotient value. Construction does not enumerate an infinite coefficient family.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
