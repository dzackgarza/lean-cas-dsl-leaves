# Bialgebras over a commutative ring — implementation research

## Version 0

The concrete requirement comes from Sage's [Algebras functor](https://doc.sagemath.org/html/en/reference/categories/sage/categories/algebra_functor.html), the original FR-072 monoid-algebra adjunction, and the maintained [group algebra source questions](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/algebras/test_group_algebra_functor_archive.sage). These exercise the actual augmentation of ℤ[C₃], the underlying module functor, the distinction between ℤ[C₂] and ℤ[S₃], and the map ℤ[C₂]→ℤ[C₄] along the specified inclusion.

**Native comparison.** Sage's `M.algebra(R)` has the basis indexed by the actual monoid; the installed `sage/categories/algebra_functor.py` implements `coproduct_on_basis(g)` as the native tensor of two terms with that same basis label. `sage/categories/group_algebras.py` supplies `antipode_on_basis`, `counit_on_basis` and `counit` on group algebras. The maintained [Sage Extensions group algebra](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/algebras/group_algebras.py) provides the actual `Groups().group_algebra(R)` functor, including the linear extension of an actual group arrow, `group_inclusion()` and the retained augmentation. Use its actual chosen basis and tensor/map interface to extend the declared comultiplication on basis elements and the antipode when needed; use the native Sage coalgebra calls when the existing parent realizes the selected basis directly. If using a distinct native group algebra parent, retain the two basis-linear comparisons, not an identification by its dimension. GAP [algebras](https://docs.gap-system.org/doc/ref/chap62.html) and Oscar [associative algebras](https://docs.oscar-system.org/stable/NumberTheory/associative_algebras/) supply algebra objects and multiplication/maps; neither their generic algebra constructors nor matrix arithmetic alone select a coalgebra or the actual counit. In the initial group-algebra pipeline the existing Sage functor and its augmentation already retain the maps needed for group modules, so reuse these with the native coalgebra operations instead of constructing a second group ring.

**Complete dependent interface.** For b=∑a_m[m] in R[M], group-likeness requires ∑a_m=1 and, by comparing tensor basis coefficients, a_m²=a_m and a_m a_n=0 for m≠n. Over the initial integral-domain coefficients this forces precisely one coefficient 1 and all others zero; conversely each basis element is group-like. Thus the actual map m↦[m] is an isomorphism of monoids M≅GpLike(R[M]) on this domain, with inverse reading the unique support label. This also gives the group-like predicate on the actual algebra element, including rejection of an arbitrary sum. The assertion is not valid for general coefficient rings with nontrivial idempotent decompositions. For the adjunction with an admitted bialgebra B, a supplied monoid map into its group-like submonoid extends linearly on [m]. Preservation of multiplication and unit follows from the monoid map, preservation of comultiplication and counit from group-likeness. Conversely a bialgebra morphism restricts to such a map; extension and restriction are inverse because the monoid basis spans. Keep the actual transpose and its unit/counit. No search for arbitrary group-like elements of an arbitrary algebra is implied by that proof. On the first finite monoid/group algebra domain the above coefficient comparison provides the actual finite group-like realization.

### Actual monoid linearization and recognition

The earlier [coefficient-action repair](https://github.com/dzackgarza/research/commit/00c82ca53cb1a49eab0a7fadff0a2a640030f3c1)
introduced the retained coefficient inclusion instead of assuming an integer
was already a group-ring point; the later [action-owner repair](https://github.com/dzackgarza/research/commit/d10c0d73cc5838beb9b6430610794d3d3bf0bd60)
constructed the linearized action in Rings rather than the source group-algebra
category, because its endomorphism-ring target need not be a group algebra.
The [earlier functor repair](https://github.com/dzackgarza/research/commit/0eb0a8cda7acb975e6dd54297840b6fe19de76e6)
retained actual source and target bases and the tensor-square arrow, using
the group homomorphism law rather than re-testing every basis pair. The
general monoid-algebra construction must preserve these boundaries:
the basis inclusion is into the multiplicative monoid (not always its units),
and the group-like counit can have a different selected target presentation.
The formal owner's MonoidAlgebra.augmentation in
[LeanCategories/Algebra/MonoidAlgebra.lean](https://github.com/dzackgarza/lean-categories/blob/583c73c7/LeanCategories/Algebra/MonoidAlgebra.lean)
already fixes coefficient sum as a ring morphism, not a group-specific operation.

Use native Sage monoid algebra multiplication and coproduct, and the
[domain's module_morphism(on_basis=..., codomain=...)](https://doc.sagemath.org/html/en/reference/modules/sage/modules/with_basis/morphism.html)
for actual basis-linear extensions. The installed Sage
FiniteMonoids().example().algebra(ZZ) returned a native coproduct of a
basis point and exposes counit; a native CombinatorialFreeModule morphism
sending two distinct basis labels to one returned coefficient 3 for inputs
of coefficients 1 and 2. This establishes native primitives, not admission
or end-to-end DSL delivery. On a GAP-selected monoid table, retain the
label bijection and multiplication comparison in the existing Sage
monoid-algebra realization; do not silently substitute a group or treat
a dictionary of target labels as a linear map. The existing alternatives
above have no reason to replace these proven native operations.

For the finite monoid M={z,u} with z absorbing and u the unit, the
multiplication is associative (a product is u iff every factor is u).
In Z[M], e=[z] is nonzero, e²=e and e≠1=[u] by independence of the
basis. It is group-like by the basis coproduct and counit. If an
antipode existed then e S(e)=ε(e)1=1; multiplying by e gives e=1,
a contradiction. The constant map to u preserves both operations and
its linear extension sends e+2[u] to 3[u], not 2[u] or [u]. The constant
map to z preserves multiplication but not the unit. On every basis
label the extension of a monoid map preserves unit, multiplication,
diagonal and counit by the monoid law and linearity; coefficient
collisions do not alter these equations. The unit of the adjunction
is the basis map to group-likes and the counit is the linear extension
of their inclusion, so each triangle is identity on its generating
basis or group-like points, respectively. This proves the actual
independent monoid-algebra fixture, including the two negative cells.
