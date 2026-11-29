# Rings category implementation

Category: `cat.rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catrings-rings) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [numbers.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/numbers.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas), [rx06-reindexing.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx06-reindexing.cas). Required closure: Exact parents and actual coefficient maps → scalar operation and selected additive/multiplicative views. [019-semirings](../019-semirings/spec.md), [022-commutative-rings](../022-commutative-rings/spec.md).

**@1.** [polynomials.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/polynomials.cas), [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas), [rx07-f9-transport.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx07-f9-transport.cas). Required closure: Polynomial and matrix parents → actual evaluation/maps; F9 quotient presentation and comparison. [001-sets](../001-sets/spec.md)@3, [023-fields](../023-fields/spec.md)@1, [025-modules-r](../025-modules-r/spec.md)@0.

**@2.** [several_variables.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/several_variables.cas), [factorization.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/factorization.cas), [exact-algebraic.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/exact-algebraic.cas). Required closure: Real/complex algebraic coefficients and actual maps into polynomial rings; [023-fields](../023-fields/spec.md)@2, [001-sets](../001-sets/spec.md)@4.

**@3.** [series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/series.cas), [rx09-successor-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx09-successor-series.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Coefficient map, exact lazy series, truncation quotient and scalar-map action; [038-hausdorff-topological-commutative-monoids](../038-hausdorff-topological-commutative-monoids/spec.md) and [001-sets](../001-sets/spec.md)@6.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℤ,ℚ,ZMod(n) as objects of Rings (n∈ℕ, including ZMod(0) when selected). For R∈Ob(Rings), k∈ℕ, numeral_{R,k}:1⟶U(R). Negative integer numerals use the selected negation; a numeral is a point of R's carrier, not a host number. | obj.rings.integers, obj.rings.rationals, obj.rings.integers_mod, num.rings. |
| @0 | For R∈Ob(Rings), add_R,mul_R:U(R)×U(R)⟶U(R); neg_R:U(R)⟶U(R); for selected k∈ℕ, pow_{R,k}:U(R)⟶U(R). zero_R and one_R are numeral points. Subtraction is addition composed with negation. | op.rings.add, op.rings.mul, op.rings.neg, op.rings.pow; num.rings. Subtraction is add with negation under the admitted agreement. |
| @0 | For R,S∈Ob(Rings), f:U(R)⟶U(S) preserving +,×,0,1 determines the actual ring morphism φ:R⟶_Rings S. Application to a point a:1⟶U(R) is U(φ)∘a:1⟶U(S). Composition and equality use actual ring maps. | Actual ring-hom type; selected map constructors and generic application. Integer coefficient map at CommutativeRings. |
| @0 | The declared functors Rings⥤Monoids, Rings⥤AdditiveGroups, Rings⥤AdditiveCommutativeMonoids, Rings⥤Semirings, with actual object and map actions and registered natural comparisons of the carrier routes. | fun.rings.multiplicative_monoid, fun.rings.additive_group, fun.rings.additive_commutative_monoid, fun.rings.semiring; actual declared comparison/derivation cells (including cmp.rings.carrier). |
| @0 | Use the unique unital ring hom ℤ→R for signed numerals; finite sums/products use the two actual operation roles. | numbers.cas; RX05; integerCoefficients in RX06. |
| @0 | For the selected integer coefficient quotient ℤ→ZMod(n), retain its kernel (n), the quotient comparison and actual map on coefficients. General ring-map evaluation retains the selected source and target. | RX06, RX10; spike/modules.cas; Ideals@0. |
| @0 | Characteristic on the selected scalar rings is the nonnegative generator of the kernel of ℤ→R, with its natural-point observation. | Original category_examples_spec.sage characteristic/finite-field refinement; selected exact integer and residue fields. |
| @0 | For finite admitted scalar/table rings and selected maps, compute actual product/equalizer and their induced homs. For a ring hom f, the two-sided kernel ideal and image subring determine R/ker f≅im f and the actual quotient/descent maps. Generated subring uses closure under both selected operations, negation and constants. | Ring hom and quotient/ideal universal property; use actual operation roles, not a merged multiplication/addition table. |
| @1 | For R∈Ob(CommutativeRings), n∈ℕ, Polynomial R and Matrix(Fin n,Fin n,R) as actual RingCat objects. Actual constants/variable and induced coefficient morphisms use the selected ring structure. | obj.rings.polynomials, obj.rings.matrices; selected formal polynomial constants/variable and matrix constructions. Matrix det/rank/etc remain Sets-owned. |
| @1 | Extend numeral points, addition, multiplication, negation, fixed-exponent powers and actual ring morphisms to the admitted polynomial, matrix and quotient-ring objects including the selected F9 presentations. | Same operation IDs, actual coefficient/size parameters; unit inverse through Groups, division through Sets. |
| @1 | Matrix ring with its actual finite free coordinate objects has underlying points Mat_n(R), composition/multiplication from End_R(R^n) when the handedness and matrix convention are fixed; for the admitted commutative R retain the actual ring isomorphism. For R commutative, det of an endomorphism of a finite free module is induced by its top exterior power and the scalar action on that rank-one module; trace by evaluation/coevaluation of the dual; charpoly by det(tI−A) in R[t]. Compare to the intrinsic endomorphism operations in Modules@0 via actual coordinates.  | Modules@0; [Stacks determinant](https://stacks.math.columbia.edu/tag/0FJ9); existing Sets matrix operations are coordinate realizations. |
| @1 | On a selected polynomial ring R[x] use its actual coefficient and variable maps, degree including bottom for zero, coefficients/support as finite exponent family, evaluation and induced ring maps by the polynomial universal property. The general commutative and factorization operations are owned by CommutativeRings@1/Algebras; this ring presentation supplies their underlying arithmetic.  | Actual polynomial algebra and coefficient map. |
| @2 | ℝ,ℂ and MvPolynomial(Fin n,R) as actual ring objects; extend the preceding morphisms to exact algebraic points and admitted multivariate polynomial coefficients, retaining the actual coefficient morphisms. | obj.rings.reals, obj.rings.complexes, obj.rings.mv_polynomials; same operations and actual coefficient maps. |
| @2 | For the selected finite-variable polynomial objects retain coefficient and variable maps and the actual total degree. A partial derivative is a derivation on the actual polynomial object (needed later for the geometric Jacobian), not an independent evaluation rule. | several_variables.cas; #9 Jacobian locus and differential dependencies. |
| @3 | For commutative R, PowerSeries R as actual ring object, extend numeral/add/mul/neg/pow on its admitted lazy representations, with selected constant/variable maps. | obj.rings.power_series; retain coefficient function and selected variable/constant maps. |
| @3 | For commutative R and n∈ℕ, Q=PowerSeries(R)/(Ideal.span{t^n}) as a ring object; π:PowerSeries(R)⟶_Rings Q is the quotient map. For φ:R⟶_CommRing S, induced ring map PowerSeries.map(φ):PowerSeries(R)⟶_Rings PowerSeries(S). The computed quotient value is a point of U(Q). | Required formal quotient/projection and induced coefficientwise ring map (commutative owner where appropriate); their actual forgetful actions give the Sets ports. Equality of truncated values uses the actual quotient. |
| @3 | Use the actual coefficient map and finite truncation quotient. Evaluate inverse only on the admitted series-unit locus when required by a selected expression, retaining its coefficient map. Do not decide vanishing or order of an arbitrary lazy series. | series.cas; spike/calculus-series.cas; RX09. |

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
