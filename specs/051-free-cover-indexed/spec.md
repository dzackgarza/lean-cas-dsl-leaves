# Indexed free covers

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.free_cover_indexed`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). See the [higher categorical notation](../README.md#mathematical-api-notation).

For a ring R (left modules; R need not be commutative) and S∈Sets,
FreeCover(R,S) is
the full subcategory on epimorphisms in the structured-arrow
category out of StandardFreeModule(R,S)=R^(S). This is the actual
LeanCategories.Modules.FreeCover definition, not a new record of
generators. It is the degree-zero epi augmentation of the
formal owner's truncated-resolution theory (FOUNDATIONS 13.10–13.11).
The family presently has discrete selected parameters; an index
bijection supplies a separate actual change-of-presentation
isomorphism, not an arbitrary reindexing operation of that family.

## Workload and dependency closure

**@0.** [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas) and [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Actual finite free extension/epi from selected index, relation kernel, coefficient lifting and comparison of two selected covers; [025-modules-r](../025-modules-r/spec.md) and [047-ideals-r](../047-ideals-r/spec.md) where the image is an ideal.

**@1.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Actual finite free extension/epi from selected index, relation kernel, coefficient lifting and comparison of two selected covers; [025-modules-r](../025-modules-r/spec.md) and [047-ideals-r](../047-ideals-r/spec.md) where the image is an ideal.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For every ring R (left modules; R need not be commutative), S∈Sets and q:R^(S)↠M in Mod_R, the epi augmentation q is a point of FreeCover(R,S). An arrow to q':R^(S)↠N is f:M→N with f∘q=q'. Retain q and its actual codomain. | Modules/TruncatedResolutions.FreeCover, StandardFreeModule and the registered family fam.free_cover_indexed. Require the actual constructor and projections for admitted covers. |
| @0 | Forget:FreeCover(R,S)→Mod_R sends q↦M and an actual cover-preserving map to f. | fun.free_cover.forget, FreeCover.forget. |
| @0 | For a finite family a:S→U(M), extend along the free-module adjunction to R^(S)→M; its image factorization yields q:R^(S)↠I and i:I↪M. The point of FreeCover(R,S) is q, and the actual selected mono is retained through the subobject interface. | Finsupp.linearCombination, Finsupp.range_linearCombination, actual module image/quotient functors. |
| @0 | For a selected image or finitely generated module, select a finite S and a free-cover point in the corresponding fibre; recover the actual family by evaluating q on the canonical basis. For ideals compose with the selected ideal inclusion. A selected index bijection transports the free cover by the corresponding free-module isomorphism. | Existing free-cover construction and formal image factorization; expose the actual finite-cover choice family and comparison, not a generator-vector type. |
| @0 | For q:F_R(S)↠M, relation submodule K=ker(q) with actual inclusion; evaluating q at e_s gives the generator family. A point y∈M has representation fibre q⁻¹(y); select coefficients in it and retain its torsor under K. For a map g between actual covers with fixed index S, decide the cover-preservation equation g∘q=q′, and compose actual cover-preserving arrows. | FOUNDATIONS 13.10–13.11,73–74; actual kernel, solution fibre and cover morphism. |
| @0 | For two covers q:F_R(S)↠M, r:F_R(T)↠N and abstract f:M→N, compatible free lifts form the fibre of descent Comp(q,r)→Hom_R(M,N). Comp is the subobject of Hom_R(F_R(S),F_R(T)) on A(ker q)⊆ker r. Compute descent f from A and, conversely, select A with rA=fq; difference of two lifts factors through ker r. This is a chosen lift comparison, not an identification of FreeCover morphisms with all matrices.  | FOUNDATIONS Theorem 74.3; actual linear extension and quotient descent. |
| @0 | For admitted free M, choose basis framing e:F_R(T)≅M in the actual BasedModule fibre; its forward and inverse identify generator coordinates of q but do not make q invertible. For different index S,T, evaluate selected reindexing along a bijection by the free functor, retaining its inverse map.  | Actual FreeCover, BasedModule and Coord comparisons; free is property, chosen basis structure. |
| @1 | For actual polynomial/finite integral covers, extend kernel, solution-fibre and compatible-free-lift operations of @0; return chosen finite relation generators and their comparison to the kernel, not a replacement for the kernel. | FOUNDATIONS §§74–78, actual free-presentation calculus. |

## Version 0

The initial computational domain is finite S, with selected integer,
rational and admitted finite coefficient-ring presentations. Use
the actual free extension and ordinary image/quotient data. The
finite-support module compares to the actual product module when S
is finite. Preserve the chosen index and cover through applications
and the ideal-generation roundtrip. A finite generating cover does
not assert that the target is free or that the cover is a derived
equivalence. The general indexed free module and resolution meaning
remain those of the formal owner's definitions.

## Version 1

Finite free covers over ℤ for the selected integral presentation consumers, and over the polynomial coefficient rings of Modules@2 only on the selected affine relation domains. Compute actual relation submodules, lifts and syzygy presentations. For a fixed finite source and actual free cover all maps are still cover-preserving; use the separate chosen-lift comparison for arbitrary abstract maps.
