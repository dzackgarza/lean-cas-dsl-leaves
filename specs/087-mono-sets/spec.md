# Sets with injective maps

Category family: `MonoSets`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native research](research.md). Use the actual wide subcategory of Sets on monomorphisms, not the arrow category of mono objects.

## Workload and dependency closure

The native [fixed-cardinality subset test](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) requires direct image of two-element subsets along an inclusion Fin(3)→Fin(5) and rejects a noninjective map as a map of that source category. The independent source is [finite-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-functor-actions-v1.cas). Depends on Sets@1, finite maps, subobject/image and Core(Sets).

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects are sets; maps X→Y are actual injective functions with their mono evidence. Identity and composition retain these maps and injectivity. Forget is the faithful inclusion into Sets; a core bijection gives its actual injective arrow. | Mathlib wide subcategory on monos or its actual selected construction. |
| @0 | For n∈ℕ the object Sub_n(X)={A∈𝒫(X): A has cardinal n} and its direct image under a mono f form a functor MonoSets→MonoSets. The image of a finite A is bijective to A by the restriction of f; if f[A]=f[B], injectivity gives A=B. The selected restriction and inverse on the image are the actual maps. | Actual power object, finite cardinality, direct-image map and mono restriction; the source restricts to core and TwoSubsets at n=2. |
| @0 | The inclusion of Sub_n into 𝒫 is natural with respect to the actual direct-image action; preserve each square and compose actual maps. A general noninjective map is not automatically a MonoSets map, even if some selected subset's image happens to have size n. | Actual natural transformation and property admission. |

## Version 0

Finite labeled sets, supplied finite graphs, and finite n including zero and n exceeding the carrier size. Use the full injective-map condition on the supplied domain, not a search for a different arrow.
