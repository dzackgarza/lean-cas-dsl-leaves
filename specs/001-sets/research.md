# Sets implementation research

## Engine decision

**Decision.** Implement the initial concrete Sets, Core(Sets) and Cardinals
interfaces with the existing Sage-family APIs, using the installed SageMath
in the shared research image and the existing adapters. The tested modular
passagemath distribution provides the same relevant APIs. Use direct
`sage.*` imports to make that wiring reusable across both distributions.
For symbolic image sets, predicate-defined subsets and intervals, use
SymPy's existing symbolic set operations in the same category implementation.
This is a leaf-local engine choice; the public contract and kernel are
independent of every one of these libraries.

The first two versions require exact quoted-atom equality, finite extents,
cardinality, set algebra, products, coproducts, powers and their selected
maps. Sets@2 adds named number domains, finite functions and pullbacks.
These are the deciding requirements. In particular, the cost of reusing
an existing finite set is not the whole cost: an implementation must
carry its actual maps into subsequent computations and compose with other
category implementations.

### Concrete wiring

| Declared computation | Selected native API |
|---|---|
| Finite extent | `sage.sets.set.Set(points)` on the actual decoded atoms |
| Cardinality | `S.cardinality()`, returned as the declared exact cardinal |
| Membership / extensional equality | `x in S` / `S == T` on the selected finite sets |
| Set algebra | `issubset`, `union`, `intersection`, `difference`, `symmetric_difference` |
| Product and projections | `sage.categories.cartesian_product.cartesian_product([S, T])`; retain the product and `cartesian_projection(i)` |
| Tagged coproduct | `DisjointUnionEnumeratedSets(Family([S, T]), keepkey=True)`; retain the source tags and actual injections |
| Power object | `sage.combinat.subset.Subsets(S)` and its exact cardinality |
| Finite functions and bijections | `sage.sets.finite_set_maps.FiniteSetMaps(A, B).from_dict(graph)`; retain the native map, domain, codomain and supplied inverse when applicable |
| Map composition | `FiniteSetMaps(A, C)(lambda x: g(f(x)))` with the actual composable native maps |
| Finite pullback | Reuse the existing set-limits adapter's product/filter construction with native map application and equality; return the selected subset and its two actual projection maps as native finite maps |
| Named domains | `ZZ`, `QQ`, `Zmod(n)` and existing Sage/GAP parents |
| Symbolic set descriptions | SymPy `ImageSet`, `ConditionSet`, `Interval` and its native set operations; use the actual declared domain, predicate and map |

Reuse [the existing leaf implementations](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/7d511a0/backends):
`sage_backend.py`, `sage_set_limits.py`, `sage_power_set.py`,
`sage_fin_rev.py` and `sage_symbolic.py`. Adapt their existing computational
calls to the released typed category interface. Use the native Python contract
binding directly. Finite maps and products should retain native objects and
actual defining maps, rather than substitute an apex size or compare serialized
JSON for mathematical equality.

Sage's [sets](https://doc.sagemath.org/html/en/reference/sets/sage/sets/set.html),
[products and projections](https://doc.sagemath.org/html/en/reference/sets/sage/sets/cartesian_product.html),
[tagged unions](https://doc.sagemath.org/html/en/reference/sets/sage/sets/disjoint_union_enumerated_sets.html),
[subsets](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/subset.html)
and [finite maps](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_set_maps.html)
are the relevant existing implementations. Use unordered `Set` for extents;
`FiniteEnumeratedSet` retains enumeration order and repetitions. A generic
`SetMorphism` over raw string sets failed coercion in the installed Sage;
native `FiniteSetMaps` correctly accepted actual labeled sets and maps.
For explicit finite maps use that API rather than relying on generic
`SetMorphism` coercion. Native product elements admit their existing
projection maps, though coercing raw string pairs through the generic product
constructor failed on unordered `Set` factors. The product retains the
actual factors and selected maps.

The native-cardinality operation is exact, including large finite values.
An engine's infinity marker alone does not distinguish countable and
uncountable cardinals; encode the declared cardinal using the actual
selected domain. Formal meaning and exactness remain upstream.

### Comparative engine selection

The following comparison uses actual released software and the required
mathematical interfaces. All eight named alternatives were exercised using
the shared research image's existing interpreters, including isolated
environments for the three distributions not already installed. The latter
used CPython 3.14.10, published packages and the existing compiler; the
shared installed environment was left unchanged.

| Engine | Concrete capability and decision |
|---|---|
| **SageMath 11.0.beta5** | Direct string atoms, set algebra, exact cardinalities, products, native projections, tagged coproducts, powers, named domains and labeled finite functions all exercised. `FiniteSetMaps` also supplies native maps for composed functions and pullback legs. The installed image and existing set/limit/map/parent integrations make this the smallest initial wiring job. |
| **passagemath-categories 10.8.14** ([package](https://pypi.org/project/passagemath-categories/), [distribution documentation](https://passagemath.org/docs/latest/html/en/reference/spkg/sagemath_categories.html)) | The same direct Sage module imports passed finite-set algebra, product/projection, tagged coproduct, power-set and empty-product checks. Adding the documented test extra, which supplies `passagemath-repl`, made the named-domain and native labeled finite-map checks pass. The categories-only environment lacks `sage.all`; use module-level imports. Its dependency `memory-allocator<0.2` required a source build on CPython 3.14. This is a tested alternate distribution for the selected Sage-family adapter, not a second mathematical implementation. Keep full Sage in the existing image; use the modular distribution when a separately deployable provider is needed. |
| **SymPy 1.14.0** ([set API](https://docs.sympy.org/latest/modules/sets.html)) | Finite construction, extensional equality, membership, algebra, native `ProductSet`, `DisjointUnion`, `PowerSet` and symbolic image sets were exercised. Distinct free `Symbol` and `Str` atoms did not give decidable nonmembership in this domain; exact encoded atoms did. Its natural representation of symbolic set expressions is valuable for later symbolic ports. Use it for those ports, while retaining Sage's existing finite-map and algebraic-parent integration for concrete sets. |
| **GAP 4.16.1** ([proper sets](https://docs.gap-system.org/doc/ref/chap21.html), [collections](https://docs.gap-system.org/doc/ref/chap30.html)) | Native `Set`, `Size`, membership, equality, set algebra, `Cartesian`, `Combinations` and tagged products passed. `Size(Integers)` returns infinity. A viable finite-set implementation. Reuse the existing GAP residue and group adapters; migrating all set/limit operations to GAP adds unnecessary new integration relative to the installed Sage-family interfaces. |
| **Julia 1.12.7** ([Base collections](https://docs.julialang.org/en/v1/base/collections/), [Catlab categorical algebra](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/)) | Native `Set{String}`, equality, membership, set algebra and `Iterators.product` passed. Oscar is installed. Catlab supplies finite-set morphisms and actual limit/colimit cones and universal maps; this is a useful existing categorical implementation for larger finite diagrams. Catlab and Combinatorics.jl were absent from the active load path, so their execution was not part of these checks. The initial concrete domain is already covered by Sage-family calls; use Catlab's published interface when its finite categorical algorithms are required, retaining the actual identifications of labeled sets with its finite representatives. |
| **Macaulay2 1.24.11** ([Set](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/___Set.html)) | Native `set`, `#`, membership, equality, algebra, `**` and `subsets` passed with string atoms. Its finite-set implementation is viable, but the initial categories have reusable Sage adapters and no M2 provider; choose M2 for the algebraic computations to which its existing interfaces apply. |
| **Sagebrush 0.10.4** ([released package](https://pypi.org/project/sagebrush/), [source](https://github.com/sagemathinc/sagebrush)) | The actual `sagebrush.sage.Set` handles duplicate string atoms, equality, membership, union/intersection/difference and exact cardinality. `Subsets(A).cardinality()` returned the exact large power-set cardinality. The tested Sage compatibility namespace lacks `cartesian_product`, `CartesianProduct`, `DisjointUnionEnumeratedSets`, `FiniteEnumeratedSet` and `SetMorphism`; `Hom(A,B)` for these sets raised `NotImplementedError`, and `ZZ.cardinality()` and `QQ.cardinality()` were unavailable. Good direct reuse for the supported native computations, including finite sets, but not a drop-in implementation of the selected set/map/limit interfaces. Its research engines remain attractive for their actual exact linear-algebra, polynomial and number-theory domains. |
| **Symox 0.1.2** ([released package](https://pypi.org/project/symox/), [structural sets](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md)) | The actual package passed finite encoded-atom construction, equality, membership, union/intersection/difference, products, powers and tagged coproduct cardinality, and constructed native symbolic image and condition sets. The documented implementation has finite power-set enumeration limits and incomplete algebra mixing structural and native sets. These are concrete limitations on treating it as a general replacement for SymPy. Use the established SymPy set API for the selected symbolic ports; Symox can realize supported ports under the same contract without imposing a native language on the leaf. |

The comparable finite examples used sets of sizes two and three sharing
one atom, duplicate and empty inputs, equality after reordering, membership,
set algebra, a product of size six, a tagged coproduct of size five and a
two-element power set of size four where the corresponding API exists.
For the SymPy/Symox probes the literal string domain was encoded injectively
as exact integers with the nonzero-prefixed UTF-8 bytes; this is a probe
encoding, not the public representation. Both returned the correct finite
construction results and the exact value 1267650600228229401496703205376
for the cardinality of a 100-element power set through their native
`__len__()` method; Python's ordinary `len()` overflowed. Sage, passagemath
and Sagebrush returned that integer via their native `cardinality()` API.
Sage and passagemath returned actual product projections, zero-factor
product cardinality one and empty-times-infinite cardinality zero. Sage's
native finite-map constructor also passed labeled application, composition,
inverse application and the concrete pullback with both maps; passagemath
passed native labeled-map construction and application. The exact product
and pullback operations above therefore use real library primitives,
not a new set or function algebra.

These results justify the concrete engine assignment for the initial
category versions. They are comparisons of the relevant engine APIs,
not a claim of complete symbolic-set decidability or a completed
kernel–leaf implementation. Establish the full published category
interfaces and exercise the independent literal mathematics through
the real checked session as specified in the category milestones.

## Version-specific implementation choices

### Version 0

Use the tested Sage Set, exact string atoms and FiniteSetMaps. Retain the actual selected extent, inclusion and graph maps; native equality of the selected finite maps must compare the whole graph, not their handles.

### Version 1

Use Sage cartesian_product, DisjointUnionEnumeratedSets(keepkey=True), Subsets and finite-set operations; return actual defining maps, including zero-factor products.

### Version 2

Use exact native named Sage parents, FiniteSetMaps and product/filter pullbacks with both actual projections; countable inputs retain their exact domain representation.

### Version 3

Use native integer ideal generation plus its normalized principal-generator selection (or fuse through Sage ZZ.gcd with the declared comparison), factor, is_prime (on positive absolute values for the integer prime-element predicate), PolynomialRing and native degree/evaluation/factor/roots, exact matrix det/trace/rank/charpoly/inverse (native rank is encoded as the finite cardinal of the actual linear-map image; the natural observation uses the declared finite-cardinal comparison) and finite folds of the selected parent. Keep the factorization unit and exponents and both root support and root multiplicities. Translate zero-polynomial degree to WithBot bottom. For maps use actual coordinate representations and Sage native homomorphisms.

### Version 4

Use Sage AA/QQbar for exact algebraic coefficients and roots, and SymPy ImageSet, ConditionSet, Range and finite-set operations for the declared symbolic families. Use existing exact polynomial roots for bounded/root predicates rather than general undecidable symbolic equality. For approximation enclose the actual AA value with RealIntervalField, extract exact rational endpoints using exact_rational(), choose a rational in that enclosure and refine precision until its certified error bound is strictly less than the requested tolerance. Preserve both tolerances and the source. The shared image exercised the enclosure API, exact complex square root and repeated polynomial root multiplicities.

### Version 5

Use Sage polynomial derivative/integral and existing symbolic Sage/SymPy limit, integrate and composition APIs on the admitted function domains. SymPy is the symbolic implementation choice; Sage native polynomial differentiation/integration keeps exact coefficient parents and actual module maps. Build differential/primitive coset outputs with the selected declared coordinate and constants maps; a held symbolic expression is not an exact evaluated result.

### Version 6

Use Sage LazyPowerSeriesRing with actual callable coefficients and the selected scalar parent. Evaluate only demanded coefficients; add_bigoh(n) supplies the native truncation calculation, not the mathematical quotient constructor. Return the actual declared quotient value and map. In the shared image LazyPowerSeriesRing(QQ,"t")(lambda n: QQ(n*n), valuation=0) returned coefficients 0,1,4,9,16 and the expected truncation through degree four.

## Mathematical basis of the API

The ordinary diagram formulas realize the universal properties: compatible tuples are precisely cones on points, and maps out of the quotient of the disjoint union are precisely cocones. For inverse image, f[A]⊆B iff A⊆f⁻¹[B], and f⁻¹[B]⊆A iff B⊆∀_f(A), directly by their quantified definitions. These supply the adjunctions. See FOUNDATIONS §§4,40–46. These are classical operations, not formulas for arbitrary homotopy colimits.
