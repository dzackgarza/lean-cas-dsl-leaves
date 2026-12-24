# Finite-rank free covers

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.free_cover`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). See the [higher categorical notation](../README.md#mathematical-api-notation).

The actual registered FreeCover(R,Fin(n)) category is the
finite-coordinate specialization of the indexed free-cover family.
Use the declared comparison at the formal owner and the same native
computations; the two registered families do not create two generator
algebras.

## Workload and dependency closure

**@0.** [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas) and [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Actual finite free extension/epi from selected index, relation kernel, coefficient lifting and comparison of two selected covers; [025-modules-r](../025-modules-r/spec.md) and [047-ideals-r](../047-ideals-r/spec.md) where the image is an ideal.

**@1.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Actual finite free extension/epi from selected index, relation kernel, coefficient lifting and comparison of two selected covers; [025-modules-r](../025-modules-r/spec.md) and [047-ideals-r](../047-ideals-r/spec.md) where the image is an ideal.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For every ring R (left modules; R need not be commutative) and n∈ℕ, FreeCover(R,Fin(n)) has objects q:R^(Fin(n))↠M and the actual cover-preserving linear morphisms f. Compare the free source with R^n via the finite-index finite-support equivalence. | Modules/CatalogueRegistration.freeCoverCategory, fam.free_cover, Modules/TruncatedResolutions.FreeCover. |
| @0 | Use the actual finite-index instance of the indexed free-cover construction and its forgetful action on the selected q and f, with the required comparison between the two family registrations. | See the [indexed free-cover API](../051-free-cover-indexed/spec.md); register the actual specialization/comparison at the mathematical owner rather than repeat the algorithm. |
| @0 | For n,m∈ℕ and actual covers q:R^n↠M,r:R^m↠N, matrix A∈Mat_{m,n}(R) relative to the selected finite free frames determines a free lift if A(ker q)⊆ker r. Compute its descent f and selected lifts of f, with equality of descendants iff the difference of the matrices has image in ker r. The finite-rank FreeCover object itself still has cover-preserving maps at fixed n, not all these free-lift morphisms.  | FOUNDATIONS 74.3–74.5 and indexed FreeCover interface; Coord in the basis case. |
| @0 | For q compute relation kernel in its actual finite free source and selected coefficients of a point as a lift along q. For a supplied presentation relation map d:R^k→R^n with im d=ker q, retain the actual augmentation and relation maps; compute the quotient comparison to coker d. Normal forms over the selected PIDs act on these actual free sources and maps.  | FOUNDATIONS §§75–78; actual quotient and chosen free presentation. |
| @1 | The finite-index comparison realizes the @1 indexed free-cover operations for selected finite n,m and actual relation matrices. | IndexedFreeCover@1 and the actual coordinate comparison. |

## Version 0

Admit the finite n-indexed domains of indexed FreeCover@0, including
n=0. A selected coordinate vector gives a map on Fin(n); extension
and image retain the actual q and inclusion. Work jointly with the
ideal and module image interfaces. The same mathematical cover is
available through both admitted family presentations.

## Version 1

Finite-rank specialization of IndexedFreeCover@1 over its exact coefficient domains, including actual relation matrices and compatible lifts.
