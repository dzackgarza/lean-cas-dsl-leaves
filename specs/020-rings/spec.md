# Rings category implementation

Category: `cat.rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℤ,ℚ,ZMod(n) as objects of Rings (n∈ℕ, including ZMod(0) when selected). For R∈Ob(Rings), k∈ℕ, numeral_{R,k}:1⟶U(R). Negative integer numerals use the selected negation; a numeral is a point of R's carrier, not a host number. | obj.rings.integers, obj.rings.rationals, obj.rings.integers_mod, num.rings. |
| @0 | For R∈Ob(Rings), add_R,mul_R:U(R)×U(R)⟶U(R); neg_R:U(R)⟶U(R); for selected k∈ℕ, pow_{R,k}:U(R)⟶U(R). zero_R and one_R are numeral points. Subtraction is addition composed with negation. | op.rings.add, op.rings.mul, op.rings.neg, op.rings.pow; num.rings. Subtraction is add with negation under the admitted agreement. |
| @0 | For R,S∈Ob(Rings), f:U(R)⟶U(S) preserving +,×,0,1 determines the actual ring morphism φ:R⟶_Rings S. Application to a point a:1⟶U(R) is U(φ)∘a:1⟶U(S). Composition and equality use actual ring maps. | Actual ring-hom type; selected map constructors and generic application. Integer coefficient map at CommutativeRings. |
| @0 | The declared functors Rings⥤Monoids, Rings⥤AdditiveGroups, Rings⥤AdditiveCommutativeMonoids, Rings⥤Semirings, with actual object and map actions and registered natural comparisons of the carrier routes. | fun.rings.multiplicative_monoid, fun.rings.additive_group, fun.rings.additive_commutative_monoid, fun.rings.semiring; actual declared comparison/derivation cells (including cmp.rings.carrier). |
| @1 | For R∈Ob(CommutativeRings), n∈ℕ, Polynomial R and Matrix(Fin n,Fin n,R) as actual RingCat objects. Actual constants/variable and induced coefficient morphisms use the selected ring structure. | obj.rings.polynomials, obj.rings.matrices; selected formal polynomial constants/variable and matrix constructions. Matrix det/rank/etc remain Sets-owned. |
| @1 | Extend numeral points, addition, multiplication, negation, fixed-exponent powers and actual ring morphisms to the admitted polynomial, matrix and quotient-ring objects including the selected F9 presentations. | Same operation IDs, actual coefficient/size parameters; unit inverse through Groups, division through Sets. |
| @2 | ℝ,ℂ and MvPolynomial(Fin n,R) as actual ring objects; extend the preceding morphisms to exact algebraic points and admitted multivariate polynomial coefficients, retaining the actual coefficient morphisms. | obj.rings.reals, obj.rings.complexes, obj.rings.mv_polynomials; same operations and actual coefficient maps. |
| @3 | For commutative R, PowerSeries R as actual ring object, extend numeral/add/mul/neg/pow on its admitted lazy representations, with selected constant/variable maps. | obj.rings.power_series; retain coefficient function and selected variable/constant maps. |
| @3 | For commutative R and n∈ℕ, Q=PowerSeries(R)/(Ideal.span{t^n}) as a ring object; π:PowerSeries(R)⟶_Rings Q is the quotient map. For φ:R⟶_CommRing S, induced ring map PowerSeries.map(φ):PowerSeries(R)⟶_Rings PowerSeries(S). The computed quotient value is a point of U(Q). | Required formal quotient/projection and induced coefficientwise ring map (commutative owner where appropriate); their actual forgetful actions give the Sets ports. Equality of truncated values uses the actual quotient. |

## Version 0

Use the actual two selected operation roles, associative/unital coherent operations, distributivity and additive inverse data. Ordinary ring laws give the finite-fold realization. Arbitrary product-domain morphisms do not become variadic ring operations.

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
