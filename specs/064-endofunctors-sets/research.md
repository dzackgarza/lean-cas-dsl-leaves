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
