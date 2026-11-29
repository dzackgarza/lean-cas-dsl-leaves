# Endofunctors of Sets — implementation research

## Version 0

**Required computations.** The selected formal functors use the base operations in
[Sets](../001-sets/spec.md): identity/constant act by the given map/identity respectively;
finite-index powers and pointwise products act by the selected product mediators;
coproduct actions use the selected injections and coproduct mediator. Finite-subset
functors apply actual direct image; List acts on a given finite sequence coordinatewise
by the supplied map. List(X) is not an eagerly enumerated finite carrier even for
nonempty finite X. Preserve the formal List object and the declared map action.
The native list-map, finite direct-image, product and coproduct requirements and
selected Sage bindings are documented in [Sets research](../001-sets/research.md).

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
