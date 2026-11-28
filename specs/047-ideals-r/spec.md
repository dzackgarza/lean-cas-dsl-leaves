# Ideals of a fixed commutative ring

Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
Public interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts).
[Implementation research](research.md).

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

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Ideal(R)=Ideal R as the inclusion category; I is the point *→Ideal(R); arrows I→J are the inclusion relation I⊆J. Its core is equivalent to Disc(Ideal R). Compare actual ideals and admit the inclusion relation. | Algebra/Ideals.Ideals, Modules/Operations.idealsCategory; expose actual inclusion-poset and core comparison, retain the existing discrete target as the invariant realization. |
| @0 | Underlying subobject: I↦(I↪R) in Subobjects(Mod_R), with actual inclusion and induced square on I⊆J. | Ideal R = Submodule R R, Submodule.subtype; complete the actual functor at lean-categories #203. |
| @0 | For a:*→U(R), principalIdeal_R(a)=span{a}∈Ideal(R), retaining the defining inclusion. For finite S and a:S→U(R), generatedIdeal_R(S,a)=span(range a)∈FinitelyGeneratedIdealCat(R), from the image of the actual R-linear free extension R^(S)→R. Empty S gives zero. | Ideal.span, Finsupp.linearCombination, Finsupp.range_linearCombination, existing module image and subobject interfaces; register the actual finite-family construction and principal specialization (#225). |
| @0 | Sum:Ideal(R)×Ideal(R)→Ideal(R), (I,J)↦I+J, the join under inclusion, with its induced maps; finite join of principal ideals gives generatedIdeal_R(S,a). Identity is zero; associativity, commutativity and idempotence follow from the join universal property. | Ideal lattice sup and finite sup, actual preorder functor. Expose the mathematical finite-family operation (not a host variadic signature). |
| @0 | For generated ideal I, choose its actual finite free cover in the pullback of FreeCover(R,S)→Mod_R along I↦underlying module of I↪R. Retain I, i:I↪R, S and q:R^(S)↠I; evaluating i∘q on the canonical basis gives a:S→U(R). Forward generation recovers the image with its factorization. | Modules/TruncatedResolutions.FreeCover and the actual indexed free-cover family (with its present discrete parameters and separately admitted changes of index); formalize the ideal fibre and actual image comparison, not a new generator-list type. |
| @0 | Principal generator fibre: G_R={(I,d): I∈PrincipalIdealCat(R), d:*→U(R), span{d}=I}, the singleton-index generating-presentation fibre on the core. Return a selected lift and its value projection. The normalized section for R=ℤ chooses d≥0 (zero if I=0). | Submodule.IsPrincipal.generator, Ideal.span_singleton_generator, actual generator presentation/normalization classifier. The ideal is not identified with d; proof of the selected relation is formal, not trusted leaf evidence. |
| @0 | For finite a:S→U(R) with principal generated ideal, the gcd generator is the value projection of the selected principal-generator lift of generatedIdeal_R(S,a). The ideal-valued construction works without principality. For initial R=ℤ use the nonnegative section; no canonical natural generator is presumed on all PIDs. | Required composition of generation and chosen section, with Mathlib span_gcd comparison to the existing binary integer specialization. |
| @0 | For φ:R→S, extension I↦I.map φ and contraction J↦J.comap φ are actual functors Ideal(R)⇄Ideal(S), left adjoint/right adjoint. For initial integer residue and coefficient maps, preserve actual ideal and comparison with generated images, not the numeric generator. | Algebra/Ideals.idealMapFunctor, idealComapFunctor, idealMapComapAdjunction; register actual family actions. |
| @0 | Quotient of the ring–ideal pair (R,I) is the commutative ring R/I with its actual quotient map. A map of pairs φ:R→S with φ(I)⊆J induces R/I→S/J. The ordinary quotient uses the classical specialization, not a substitute for a demanded derived quotient. | Ideal.Quotient and its actual quotient map/descent; CommutativeRings owns the quotient-ring object and induced morphism. |
| @0 | Annihilator on the core of Mod_R gives the ideal Ann_R(M)={r∈R:∀m,r·m=0}. Its current discrete result compares to the same point of Ideal(R) through the core inclusion. | fun.modules.annihilator and the actual core comparison, not a generator-valued result. |

## Version 0

Start with the selected integer ring, its ideals, normalized principal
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

## Implementation and verification

Realize these interfaces through their actual accepted Lean declarations,
including the poset/core comparison and the free-cover/ideal
image comparison. Work jointly with Modules, FreeCover(R,S),
CommutativeRings and the finite index interface. Purely formal
constructions use their formal path. Use the native algorithms in
research.md and the independent kernel mathematical acceptance.
