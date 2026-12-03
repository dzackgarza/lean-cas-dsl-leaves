# Endofunctors of Sets — implementation research

## Version 0

**Required computations.** The selected formal functors use the base operations in
[Sets](../001-sets/spec.md): identity/constant act by the given map/identity respectively;
finite-index powers and pointwise products act by the selected product mediators;
coproduct actions use the selected injections and coproduct mediator. Finite-subset
functors apply actual direct image. The finite direct-image, product and coproduct requirements and
selected Sage bindings are documented in [Sets research](../001-sets/research.md). List is a later computational domain, even when its argument is finite.

**Transformations.** A declared component η_X uses those same retained maps. Vertical
composition is component composition; horizontal composition uses the actual functor
map action and component composition. For admitted pointwise products/coproducts,
components of the universal maps are the selected finite-domain product/coproduct
mediators whenever those computations are demanded. The naturality and triangle laws
are formal requirements, not a finite enumeration of all objects of Sets. No
separate backend is needed for the formal functor or transformation constructor.

For an explicitly supplied finite diagram, use the comparative diagram research in
[Sets finite maps, diagrams and quotient descent](../001-sets/research.md#foundational-finite-construction-calculus). Catlab's finite diagrams and CAP
[FunctorCategory](https://homalg-project.github.io/CategoricalTowers/FunctorCategories/doc/chap1_mj.html)
provide finite-source realizations; neither makes an arbitrary endofunctor of Sets
an enumerated finite diagram. Reuse the actual selected pointwise operations, not an
invented universe of native functors or a claim of arbitrary natural transformation
search. A declared functor outside these domains needs its own mathematical/computational
interface, not a silent fallback to finite graphs.

**Source-driven variance and naturality.** The native [exponential and power-set tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) and [singleton transformation tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_the_power_set_functor_and_its_natural_transformations.sage) specify more than object cardinalities. The former evaluates the actual map induced by precomposition Fin(2)→Fin(3) and postcomposition Fin(2)→Fin(3), and tests inverse image along the parity map Fin(4)→Fin(2). The latter checks the composite power functor, actual singleton naturality and the map of an endomorphism. Reuse the native exponential_functor(), inverse_image_power_set_functor() and power_set_functor() from the maintained [Sets source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/sets/set_categories.py). The actual map action is h↦vhu, not an assumed covariance in both variables; use the existing finite-map composition and evaluation. The direct image of a singleton is the singleton of the image, proving naturality. The earlier Catlab/CAP and Sage/Gap finite-map comparisons apply to these same map computations; none requires a new function-space engine. The independent source is [finite-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-functor-actions-v1.cas).

**Pointwise constructions and selected cells.** [Mathlib functor-category limits](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/FunctorCategory/Basic.html) supplies pointwise cones and cocones and jointly reflecting evaluations. A product action is the unique map whose two projection composites are the supplied factor actions composed with the source projections; the dual equation defines coproduct action. Naturality of a pairing follows by composing with both projections and using the naturality of its supplied components; uniqueness is pointwise. Use the existing finite set mediators rather than a new functor engine. The installed Sage probe with distinct-value FiniteEnumeratedSet, native FiniteSetMaps.from_dict, Subsets, cartesian_product and DisjointUnionEnumeratedSets(Family(...),keepkey=True) checked the actual 24- and 8-point product parents, 11- and 6-point tagged coproducts, native projection equations, noninjective power map and singleton square. See the corrected native constructor domain in [Sets research](../001-sets/research.md#version-1). The singleton component already exists in [PowerSets.singleton](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Catalogue/Semantics/Foundation/PowerSets.lean); register the actual natural transformation at its formal owner, not a backend-asserted law. The finite fixture tests the actual product and coproduct maps, the universal components and the nonidentity action of the composite power functor.

## Version 1

[Sets@2](../001-sets/spec.md#version-2) owns the list map. The formal owner already defines the [list monad, unit, join and reversal](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Foundation/ListFunctor.lean) and [registered cells](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Catalogue/Semantics/Foundation/Lists.lean). Use the existing typed list representation with Sage/Python built-ins [map, reversed, list](https://docs.python.org/3/library/functions.html) and [chain.from_iterable](https://docs.python.org/3/library/itertools.html#itertools.chain.from_iterable) for flattening, applying the retained native f to each point. GAP List/Reversed/Concatenation can compute the same finite sequences, but would convert the selected Sage map and its elements across engines, without supplying additional mathematics here. Lean's List operations give the exact formal semantics, not a reason to introduce computational cases into the kernel. Neither CAP nor Catlab finite diagrams are an enumeration of List(X). No extra list library or independent monad runtime. Preserve duplicates, order, empty lists and nested-list types. The supplied native operation is only a component evaluator, not an enumeration or a decision procedure for equality of arbitrary maps on lists.
