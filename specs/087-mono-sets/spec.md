# Sets with injective maps

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `MonoSets`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native research](research.md). Use the actual wide subcategory of Sets on monomorphisms, not the arrow category of mono objects.

## Workload and dependency closure

The native [fixed-cardinality subset test](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) requires direct image of two-element subsets along an inclusion Fin(3)→Fin(5) and rejects a noninjective map as a map of that source category. The independent source is [finite-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-functor-actions-v1.cas). Depends on finite Sets@0/1, subobject/image and the finite Core(Sets)@0 bijections. Here n is a nonnegative finite arity parameter, not an element of a required named infinite carrier. Co-develop the corresponding power-object and mono-arrow operations.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects are sets; maps X→Y are actual injective functions with their mono evidence. Identity and composition retain these maps and injectivity. Forget is the faithful inclusion into Sets; a core bijection gives its actual injective arrow. | Mathlib wide subcategory on monos or its actual selected construction. |
| @0 | For n∈ℕ the object Sub_n(X)={A∈𝒫(X): A has cardinal n} and its direct image under a mono f form a functor MonoSets→MonoSets. The image of a finite A is bijective to A by the restriction of f; if f[A]=f[B], injectivity gives A=B. The selected restriction and inverse on the image are the actual maps. | Mathlib Set.powersetCard X n and Set.powersetCard.map n on embeddings, using the wide mono subcategory and the actual forgetful action. The existing TwoSubsets.onCore is only registered for core arrows; extend the formal interface without changing that declaration. |
| @0 | The inclusion of Sub_n into 𝒫 is a natural transformation on MonoSets, where the power functor is restricted to its direct-image action on monos. Preserve each actual inclusion, identity and composition. Admit the entire supplied injection; a noninjective map is invalid even when n=0 or the source family is empty. | Actual natural transformation and property admission. |
| @0 | Restrict Sub_2 along Core(Sets)→MonoSets and forget to Sets. Its natural comparison from the existing core TwoSubsets functor is the identity on subset extents, with both inverse components and the actual naturality square on each selected bijection. | Existing TwoSubsets.onCore and the upstream registered cmp.mono_sets.two_subsets_core (to establish). |

## Version 0

Finite labeled sets, supplied finite graphs, and finite n including zero and n exceeding the carrier size. The zero-size family is a singleton even on the empty carrier, while an impossible size gives the empty family. Use the full injective-map condition on the supplied domain, not a search for a different arrow or a test of cardinality preservation on a particular subset. The induced map and inclusion are actual monos. The independent kernel fixture checks the inclusion square and composite on two non-surjective injections, the core comparison in both directions, and the zero/impossible-size cases. Its arity-zero parity-map negative must fail at mathematical admission despite having a well-defined empty-subset image.
