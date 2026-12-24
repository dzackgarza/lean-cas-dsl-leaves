# Bialgebras over a commutative ring

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Bialg(R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

The Sage C.Algebras(R) construction is free linearization, not generic algebra objects. The monoid case genuinely lands in bialgebras. Depends on Monoids/Groups, Modules and AlgAss(R).

**Concrete native-source demand.** [test_group_algebra_functor_archive.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/algebras/test_group_algebra_functor_archive.sage) and the independent [group-algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/group-algebra-v0.cas): Actual augmentation, group inclusion, norm element, coalgebra and linear extension of an actual group map.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A bialgebra is an associative unital algebra with coassociative counital coalgebra structure Δ:A→A⊗A, ε:A→R that are algebra maps. Maps preserve all four operations. Retain the actual unit, multiplication, comultiplication and counit. Hopf refinement additionally retains antipode satisfying the convolution identities. | FOUNDATIONS Addendum §§12–14; monoidal algebra/coalgebra compatibility, actual Hopf classifier. |
| @0 | For commutative R and every monoid M, R[M]=R^(U(M)) (functions of finite support) with basis [m], product [m][n]=[mn], Δ[m]=[m]⊗[m], ε[m]=1. A monoid hom f induces R[f] by linear extension [m]↦[f(m)]; retain its map on all four operations. For group G the antipode sends [g]↦[g⁻¹]. At version 0 the computation is required for finite M with a supplied multiplication table. | Actual monoid/group-algebra functor (LeanCategories/Algebra/MonoidAlgebra.lean and FOUNDATIONS Addendum); augmentation ideal is kernel of ε. |
| @0 | Group-like elements of B are the multiplicative monoid {b:Δb=b⊗b, εb=1}. Supply the actual adjunction Hom_Bialg(R[M],B)≃Hom_Mon(M,GpLike(B)) with unit and counit. For commutative R, an element Σ_m r_m[m] of R[M] is group-like if and only if r_m·r_n=0 for m≠n, r_m²=r_m for every m, and Σ_m r_m=1. Hence, if R is connected (R≠0 and its only idempotents are 0 and 1), in particular if R is an integral domain, the basis map m↦[m] is an isomorphism M≅GpLike(R[M]) for every monoid M, finite or not, with inverse the unique element of the support; and connectedness is necessary: for an idempotent e∉{0,1} and m≠n in M, e[m]+(1−e)[n] is group-like and not a basis element. The functor R[−] and this adjunction exist over every commutative ring R. For R≠0 with no idempotents other than 0 and 1, B is in the essential image of R[−] if and only if the actual counit R[GpLike(B)]→B is an isomorphism; a declared basis does not decide it. Over R with nontrivial idempotents the counit criterion does not characterize the essential image: for R=𝔽₂×𝔽₂ and M=C₂, GpLike(R[M]) has four elements, so the counit R[GpLike(R[M])]→R[M] is not an isomorphism. The basis characterization does not extend to a ring with nontrivial idempotent decompositions. | Original parity FR-072 and FOUNDATIONS monoid-algebra adjunction and recognition; finite presented input domain for explicit map action. |

## Version 0

Finite monoid and group algebras over ℤ, ℚ and admitted finite fields, including selected monoid/group morphisms and coefficient maps. Use the
actual coefficient inclusion r↦r[1_M]. Linear extension of f sums coefficients
over each target-label fibre, including noninjective f. Keep the actual tensor
codomain and its map action, so coalgebra preservation means
Δ_B F(f)=(F(f)⊗F(f))Δ_A and ε_B F(f)=ε_A, with the selected tensor comparisons.
The group-like submonoid of a selected monoid algebra retains its inclusion,
unit, counit and actual map on group-likes; both transposes are the generic
adjunction compositions, not a second evaluator. The finite domain includes
the two-element monoid with an absorbing idempotent distinct from the unit.
Its basis point is group-like but not a unit; do not admit an antipode there.
Hopf structure is the admitted refinement on group algebras; no general
recognition by basis alone. Execute the independent
[monoid-algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/monoid-algebra-v0.cas)
alongside the existing group-algebra fixture. Use actual finite Monoids@0 and
ordinary finite free Modules@0 tensor/map interfaces, not advanced Hopf
recognition or all later module presentations.
