# Ideals of a fixed commutative ring

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
Public interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts).
[Implementation research](research.md).

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catideals_r) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas), [modules.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/modules.cas), [arithmetic.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/arithmetic.cas). Required closure: Generator family → free extension and image ideal → actual inclusion, chosen normalized principal generator and Bézout lift, quotient coefficient map → annihilator; [025-modules-r](../025-modules-r/spec.md)@0, [051-free-cover-indexed](../051-free-cover-indexed/spec.md)@0, [022-commutative-rings](../022-commutative-rings/spec.md)@0.

**@1.** [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec); [affine_varieties.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage), [singular_curves.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage). Required closure: Finite ideal presentation → quotient ring/map, membership and chosen coefficient lift/relations → Jacobian/saturation and actual locus; [022-commutative-rings](../022-commutative-rings/spec.md)@3, [025-modules-r](../025-modules-r/spec.md)@2, [051-free-cover-indexed](../051-free-cover-indexed/spec.md)@1, [035-algebras](../035-algebras/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

Use the [higher-categorical point and API notation](../README.md#mathematical-api-notation)
and the formal owner's FOUNDATIONS §§13, 44–49 and 73–78.
The intrinsic ordinary category is LeanCategories.Algebra.Ideals R
(Algebra/Ideals.lean), the inclusion poset Ideal R.
The present catalogue entry in Modules/Operations.lean denotes
Disc(Ideal R), canonically equivalent to its core; expose the
full poset and the core comparison upstream. Its principal and
finitely generated full subcategories already exist as
PrincipalIdealCat and FinitelyGeneratedIdealCat. The fixed
ring is selected by the point h_R:*→CommutativeRings and
pullback of the actual ideal family, not by identifying its
elements with ring endomorphisms.

**Row numbers.** The rows of this table are counted from the top as r01, r02, …. The statements of the
formal owner, [api-obligations.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/api-obligations.md),
list the same rows in another order. The correspondence is fixed and must be used in every citation:

| Row here | Subject | Row `047-ideals-r-Axx` |
| --- | --- | --- |
| r04 | extension and contraction along a ring map | A08 |
| r05 | sum of ideals | A04 |
| r06 | finite free cover of a generated ideal | A05 |
| r07 | principal generator | A06 |
| r08 | generator of a greatest common divisor | A07 |
| r01–r03 and r09–r18 | every other row | the row with the same number |

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Ideal(R)=Ideal R as the inclusion category; I is the point *→Ideal(R); arrows I→J are the inclusion relation I⊆J. Its core is equivalent to Disc(Ideal R). Compare actual ideals and admit the inclusion relation. | Algebra/Ideals.Ideals, Modules/Operations.idealsCategory; expose actual inclusion-poset and core comparison, retain the existing discrete target as the invariant realization. |
| @0 | Underlying subobject: I↦(I↪R) in Subobjects(Mod_R), with actual inclusion and induced square on I⊆J. | Ideal R = Submodule R R, Submodule.subtype; complete the actual functor at lean-categories #203. |
| @0 | For a:*→U(R), principalIdeal_R(a)=span{a}∈Ideal(R), retaining the defining inclusion. For finite S and a:S→U(R), generatedIdeal_R(S,a)=span(range a)∈FinitelyGeneratedIdealCat(R), from the image of the actual R-linear free extension R^(S)→R. Empty S gives zero. | Ideal.span, Finsupp.linearCombination, Finsupp.range_linearCombination, existing module image and subobject interfaces; register the actual finite-family construction and principal specialization (#225). |
| @0 | For φ:R→S, extension I↦I.map φ and contraction J↦J.comap φ are actual functors Ideal(R)⇄Ideal(S), left adjoint/right adjoint. For initial integer residue and coefficient maps, preserve actual ideal and comparison with generated images, not the numeric generator. | Algebra/Ideals.idealMapFunctor, idealComapFunctor, idealMapComapAdjunction; register actual family actions. |
| @0 | Sum:Ideal(R)×Ideal(R)→Ideal(R), (I,J)↦I+J, is the join under inclusion, with its induced maps; finite join of principal ideals gives generatedIdeal_R(S,a). The zero ideal is the unit/neutral element for ideal sum (I+0=I=0+I), not the identity morphism of an ideal object; associativity, commutativity and idempotence follow from the join universal property. Separately, in the ideal inclusion category the identity of I is its actual identity inclusion morphism id_I:I→I, with composition and identity laws on the actual ideal objects. | Ideal lattice sup and finite sup, actual preorder/inclusion category identity; expose the finite-family operation (not a host variadic signature) without overloading category identity with the monoidal unit. |
| @0 | For generated ideal I, choose its actual finite free cover in the pullback of FreeCover(R,S)→Mod_R along I↦underlying module of I↪R. Retain I, i:I↪R, S and q:R^(S)↠I; evaluating i∘q on the canonical basis gives a:S→U(R). Forward generation recovers the image with its factorization. | Modules/TruncatedResolutions.FreeCover and the actual indexed free-cover family (with its present discrete parameters and separately admitted changes of index); formalize the ideal fibre and actual image comparison, not a new generator-list type. |
| @0 | Principal generator fibre: G_R={(I,d): I∈PrincipalIdealCat(R), d:*→U(R), span{d}=I}, the singleton-index generating-presentation fibre on the core. Return a selected lift and its value projection. The normalized section for R=ℤ chooses d≥0 (zero if I=0). | Submodule.IsPrincipal.generator, Ideal.span_singleton_generator, actual generator presentation/normalization classifier. The ideal is not identified with d; proof of the selected relation is formal, not trusted leaf evidence. |
| @0 | For finite a:S→U(R) with principal generated ideal, the gcd generator is the value projection of the selected principal-generator lift of generatedIdeal_R(S,a). The ideal-valued construction works without principality. For initial R=ℤ use the nonnegative section; no canonical natural generator is presumed on all PIDs. | Required composition of generation and chosen section, with Mathlib span_gcd comparison to the existing binary integer specialization. |
| @0 | Quotient of the ring–ideal pair (R,I) is the commutative ring R/I with its actual quotient map. A map of pairs φ:R→S with φ(I)⊆J induces R/I→S/J. The ordinary quotient uses the classical specialization, not a substitute for a demanded derived quotient. | Ideal.Quotient and its actual quotient map/descent; CommutativeRings owns the quotient-ring object and induced morphism. |
| @0 | Annihilator on the core of Mod_R gives the ideal Ann_R(M)={r∈R:∀m,r·m=0}. Its current discrete result compares to the same point of Ideal(R) through the core inclusion. | fun.modules.annihilator and the actual core comparison, not a generator-valued result. |
| @0 | For selected generated I and a∈I, the coefficient relation is the fibre q⁻¹(a) of its actual free cover. Return a chosen coefficient family and the homogeneous relation submodule when requested. For principal I=(d) normalized, recover d and express it by the input generators (Bézout relation), retaining actual maps; a zero ideal has generator zero but need not have a unique coefficient representation.  | FreeCover and linear-system fibre; actual normalized generator section. |
| @0 | For the selected ideals of ℤ and residue rings use the actual quotient and prime/maximality comparisons where the scalar-field classifiers require them. | spike/arithmetic.cas; original category_examples_spec.sage; #7 ℤ/2 versus ℤ/4. |
| @0 | On integer and selected finite residue ideals compute zero/unit, sum, intersection, product and powers by the actual ideal operations. A finite generating family retains its augmentation; the fibre over a specified element supplies selected coefficients, including a Bezout lift for the normalized principal generator. | Native ideal operations and actual free cover; ordinary ideal calculus. |
| @1 | For the actual finite generated ideals required by the polynomial quotient and affine-locus consumers, compute sum, intersection, product and the admitted colon via their actual operations and return ideal inclusion/quotient maps. | Original affine_varieties.sage, singular_curves.sage, category_examples_spec.sage; #9 Jacobian/saturation and #7 ideal operations. |
| @1 | For the selected polynomial presentations, extend ideal generation, equality/inclusion, coefficient membership/lift and the relation kernel. | #9 affine coordinate-ring and Jacobian ideal comparisons; actual FreeCover and Modules dependencies. |
| @1 | For selected monomial order on R=K[x_s], choose a finite Gröbner generating family of I with its actual image and cover comparison to the supplied ideal. A reduced Gröbner basis over a field is normalized for that order. Reduce p∈R to its unique normal form with respect to that basis; equality in R/I is equality of these normal forms. Return the actual quotient point and selected representative separately. For an elimination order and chosen variable subset, compute contraction to the smaller polynomial ring using its actual inclusion. | Gröbner basis theorem and elimination theorem, actual quotient and ideal.comap; [Stacks Algebra](https://stacks.math.columbia.edu/tag/00AO). |
| @1 | Extend the @0 ideal comap to the selected maps between exact field polynomial rings, including polynomial substitutions, not only variable-subset inclusions. Return the ideal in the actual source and retain the supplied map; for a prime target ideal its contraction is prime. | `idealComapFunctor` and `primeIdealComapFunctor`; selected prime-localization consumer of CommutativeRings@3. |
| @1 | For a selected univariate field polynomial ideal retain its monic normalized generator; for admitted multivariate ideals the computational demand is membership/equality and the actual finite quotient, localization or Jacobian/saturation calculation. Primary decomposition, arbitrary prime testing and arbitrary zero-dimensional classification have no fixed introduction version merely from their standard definitions. | #9 affine-variety source and specified singularity/coordinate-ring requirements; actual generated-ideal and quotient comparisons. |

## Version 0

Start with the selected integer and finite residue rings, their ideals, normalized integer principal
generators and arbitrary finite families of integer elements (including
empty families, zero elements, permutations and repeats). Include the
actual ideal from the restricted residue-module annihilator, ideal
inclusion/equality, generated-ideal/free-cover interface, normalized
generator choice and the selected extension/quotient maps. Use native
Sage ideal routines and the actual free-module presentations; an integer
generator may encode the ideal only through the declared mathematical
representation.

The stated mathematical constructions are general in R and S. Subsequent
supported domains include the selected polynomial PIDs K[x] (monic
normalization) and finitely generated ideals in nonprincipal rings
without a fabricated principal generator. For a general divisibility
gcd in a GCD domain, the ideal interpretation need not agree; that
operation belongs to its distinct declared divisibility structure.
Reuse the actual FinitelyGeneratedIdealCat and PrincipalIdealCat
refinements; selecting a free cover supplies additional structure,
not the property of finite generation. A generator choice natural
on the core requires the chosen convention; no general natural
section across all PIDs is implied.

## Version 1

The exact polynomial ideals of #9 and the selected polynomial presentations: membership/equality, quotient, generating relations, Gröbner reduction with selected order, actual maps used by affine equations, polynomial-map ideal contraction for the selected localizations, Jacobian and elimination/saturation constructions. A choice of generators does not change the ideal. No unsupported general primary decomposition promise.

## Implementation and verification

Realize these interfaces through their actual accepted Lean declarations,
including the poset/core comparison and the free-cover/ideal
image comparison. Work jointly with Modules, FreeCover(R,S),
CommutativeRings and the finite index interface. Purely formal
constructions use their formal path. Use the native algorithms in
research.md and the independent kernel mathematical acceptance.
