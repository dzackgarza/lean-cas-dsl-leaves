# Commutative Monoids category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas), [composed.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/composed.cas), [fractions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/fractions.cas). Required closure: Commutative refinement of [012-monoids](../012-monoids/spec.md); finite product binder and selected factors.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

The independent [free-algebraic-constructions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/free-algebraic-constructions-v0.cas) exercises the corresponding free, product and quotient domain; the native-source demand and actual implementation comparisons are in [research.md](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a commutative monoid structure on a selected M, the corresponding actual CommutativeMonoids object and its functor to Monoids on objects and arrows. | Actual commutative monoid structure, fun.commutative_monoids.monoid. |
| @0 | Use mul_M:U(M)×U(M)⟶U(M), one_M:1⟶U(M), and power_M:U(M)×ℕ⟶U(M) at the actual monoid. For S:1⟶𝒫_fin(X), the Sets binder productOver_S:U(M)^X⟶U(M) has the selected commutative parameter. | op.monoids.mul, op.monoids.one, mor.sets.monoid_power, mor.sets.finite_product and bind.sets.finite_product; selected admitted domains as parent versions extend. |
| @0 | Use the selected commutative multiplication for finite products with empty unit. | composed.cas; factorization product; actual finite binder. |
| @0 | In the admitted exact UFD factorization domain, use divisibility and normalized associates in the multiplicative monoid. The integer gcd is the normalized ideal-generated section on ℤ (a Euclidean/PID/Bézout domain), not the general definition of gcd; the product of the normalized factors with its actual unit recovers the point. | factorization.cas; spike/arithmetic.cas; Ideals@0. |
| @0 | For the admitted finite table with its selected commutative monoid operations, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | Gcd means the divisibility-order meet (gcd-monoid meaning), not a Euclidean algorithm or a chosen normalized value. On an admitted gcd monoid (the formal owner declares the exact gcd-monoid hypotheses, including the finite-family meet and top/zero convention on its admitted locus), the divisibility preorder descends to the associate-class poset with order [a]≤[b] iff a divides b; a finite family gcd is its meet in this poset, and the selected normalization section chooses a representative only after the meet class is determined. Any UFD, Euclidean-domain or PID algorithm is one realization on its narrower computational domain; the stronger divisibility assumptions of such an algorithm do not narrow the declared gcd-monoid meaning. In a UFD the nonzero meet has the minimum prime multiplicities of the nonzero members, zero members impose no restriction, and the all-zero or empty meet is the top class [0]. The ideal-generator comparison holds only on the appropriate Bézout/principal-ideal domain: in the Bézout domain the normalized gcd of a finite family generates its ideal, whereas over ℤ[x] the elements 2 and x have gcd a unit yet (2,x) is proper with quotient 𝔽₂. Apply the polynomial divisibility specialization at Sets@3; never identify the gcd with an ideal generator outside that hypothesis. | Historical X11 and original integer gcd; actual Mathlib Associates/GCDMonoid and normalized GCD-monoid realization. For nonzero members in a UFD the divisibility inequalities are coordinatewise inequalities of prime multiplicities, proving the meet characterization; EuclideanDomain.gcd on ℤ or K[x] is a computational realization, and the normalized selected representative is additional data. |
| @0 | The free commutative monoid on a finite S is Multiset(S), with multiset addition interpreted multiplicatively, empty multiset as unit. The quotient F_Mon(S)→F_CMon(S) forgets word order, retaining multiplicities. Its universal extension to a commutative monoid is the finite commutative product on the occurrence family. The actual unit, counit and generator relabeling maps give the free/forgetful adjunction. | Actual FreeCommMonoid/Multiset comparison and commutative quotient; [Sage free commutative monoid](https://doc.sagemath.org/html/en/reference/monoids/sage/monoids/free_abelian_monoid.html). |

## Version 0

Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object.

The selected commutative coherence supplies the operation on arbitrary finite unordered index families; in the ordinary realization associativity, one and commutativity give the comparison between all finite enumerations.

The selected commutative multiplicative monoids of integers, rationals, residue rings and admitted polynomial/field parents as those parent versions become available. Use fun.commutative_monoids.monoid and fun.commutative_rings.multiplicative_commutative_monoid. Preserve actual multiplication, unit, commutativity evidence and map actions; finite products use the declared finite-product binder at the supplied structure. Do not apply this commutative structure to general square matrix multiplication.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
