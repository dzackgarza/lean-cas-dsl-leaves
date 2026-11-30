# sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0.cas and sets-maps-v0.cas: explicit finite subset, cardinal, membership, graph application, both inverse compositions. Co-develop Core(Sets)@0, Arrows(Sets)@0, Subobjects(Sets)@0 and the two predicate-element categories.

**Selected computation.** Sage Set for extensional finite atoms and FiniteSetMaps(A,B).from_dict for a total graph, with actual decoded points (not JSON strings). For non-endomap composition use the actual callable composite in FiniteSetMaps(A,C); same-endpoint maps admit native multiplication with selected action convention. Evaluate both maps in the inverse equations. The [finite-map manual](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_set_maps.html) explicitly documents from_dict, domain, codomain and action. Use native set equality/membership, and the existing sage_set_limits.py and sage_power_set.py value/inclusion machinery, correcting representation assumptions as needed.

## Version 1

**Required use and dependencies.** sets-v1.cas, sets.cas and RX02: finite products/coproducts/power objects, actual legs, maps under selected reversal, set algebra. Depends on FiniteSets@0, BooleanAlgebras@0 and Core(Sets)@1.

**Selected computation.** Reuse Sage cartesian_product, cartesian_projection, DisjointUnionEnumeratedSets(Family(...),keepkey=True), Subsets and native Set operations. Construct each actual leg by its projection or tagged injection and map its points using the same finite-map parent. Use FiniteSetMaps, rather than invent a graph algebra. Use the existing Sage Extensions selected construction API for diagrams and mediators, with the actual comparisons to the finite-map representations. See the source-based comparison under [Foundational finite construction calculus](#foundational-finite-construction-calculus).

## Version 2

**Required use and dependencies.** sets.cas, finite_sets.cas pullbacks, RX02/RX04, spike/enumeration.cas and session/cardinalities.cas. Depends on FiniteSets@1, Core(Sets)@2, Cardinals@1 and the selected linear order for bounded integer predicates.

**Selected computation.** Use ZZ, QQ, NN, Zmod, IntegerRange and the named parent maps. For finite pullback filter the native cartesian_product by equality of the actual selected graph images, then use its coordinate projections (sage_set_limits.py). For RX04 restrict IntegerRange(-isqrt(B),isqrt(B)+1) for nonnegative B and use the empty extent otherwise; retain the subtype inclusion into ZZ. The square-bound equivalence follows by integer order. Cardinality of a named countable carrier uses its actual declared countability, not any Infinity value as a universal cardinal. List maps apply the supplied function, root/factor multisets keep multiplicities.

## Version 3

**Required use and dependencies.** numbers.cas, fractions.cas, factorization.cas, polynomials.cas, linear_algebra.cas, inverses.cas and spike arithmetic/polynomials/linear-algebra. Requires Rings@0/1, CommutativeRings@0/1, Fields@0, Monoids/Groups@0, Ideals@0, Modules@0 and its arrow/core/subobject interfaces.

**Selected computation.** For integer gcd use ZZ.ideal(family).gen() with nonnegative normalization or the native gcd(family) under the proved ideal comparison. Integer factor returns unit and (factor,exponent) pairs, not support alone. Use PolynomialRing, p.degree(), p(a), p.map_coefficients with the selected coefficient map, p.factor(), F.unit(), F.value(), p.roots(multiplicities=True). Preserve zero-degree bottom and root multiplicities. Use matrix(R,...), det(), trace(), charpoly(), right_kernel(), column_space(), rank(), companion_matrix, and actual module maps for application and span. Rank is the finite cardinal of the image, not a new integer invariant. Return actual vectors/rectangular maps and basis inclusions. Use native sum/prod at the selected algebraic parent; do not iterate arbitrary infinite carriers. See [factorizations](https://doc.sagemath.org/html/en/reference/structure/sage/structure/factorization.html) and [matrix reference](https://doc.sagemath.org/html/en/reference/matrices/index.html). Reuse sage_symbolic.py and sage_presentations.py for existing calls.

**Original polynomial-domain questions X10–X11.** Use native polynomial is_irreducible() and gcd() on the actual selected ZZ[x] or field polynomial parent. The [rational FLINT polynomial manual](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_rational_flint.html) documents irreducibility via the primitive integer polynomial; the [integer polynomial implementation](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_integer_dense_flint.html) supplies the integer-domain operations. Use the existing normalized factorization if computing the predicate by composition. The UFD gcd is a divisibility meet, not a generator of the two-generated ideal in ZZ[x]. These use the same selected polynomial parent and normalization as factorization; SymPy Poly, FLINT, Nemo and Sagebrush provide real alternative gcd/factor kernels compared in Rings research. No separate polynomial arithmetic backend is needed to recover these questions.

## Version 4

**Required use and dependencies.** spike/exact-algebraic.cas, functions.cas, ellipses.cas, composed.cas, several_variables.cas, spike/polynomials.cas and #7 equal even-image/different odd-image example. Depends on Rings@2, Fields@2, CommutativeRings@2, BooleanAlgebras@1, Subobjects(Sets)@2 and selected predicate elements.

**Selected computation.** Use AA and QQbar for exact algebraic values, rational embeddings, conjugation, re/im, abs and sqrt. For approximation use RealIntervalField(p)(AA value), exact rational endpoints via exact_rational(), choose rational in the interval and increase p until the required strict error relation holds. SymPy Range/ImageSet/ConditionSet, polynomial substitution and simplify on the admitted arithmetic-progressions/polynomial families provide symbolic sets; not a generic symbolic equality oracle. E.g. even images of 2n and −2n agree via the actual negation map, odd image differs at zero. Use Sage QQbar roots on the actual selected coefficients; do not normalize all symbolic expressions by strings. Compare SymPy sets [manual](https://docs.sympy.org/latest/modules/sets.html); unlike Sage's enumeration API, SymPy supplies symbolic set representations. Keep these as one exact supported domain interface, not a retry between engines.

**Original approximation and symbolic-image questions.** For FR-078/X03 use the selected QQbar algebraic number and its exact real/imaginary coordinates (see [Sage algebraic-number API](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/qqbar.html)). Reuse the real certified-enclosure calculation at requested coordinate tolerances ε/2, obtaining rational pairs and positive bounds δ_a,δ_b. The actual complex result has value a+ib and bound δ_a+δ_b≤ε; the triangle inequality proves the relation. Retain the same exact z and the rational tolerance. This requires no new complex approximation type or separate numerical CAS. The existing exact arithmetic also supports the original X01–X02 algebraic additions and radicals; factor x^5−1 and retain all complex roots via the selected QQbar polynomial factorization (X09), not a quadratic-radical-only representation. For X12–X13 the exact native integer square root/is_square and primality decide the stated image membership and square guards. A finite interval cardinal is obtained by its actual integer-range/cardinal comparison even when enumeration would be expensive. X16 uses the selected nonzero-scalar isomorphism, not a symbolic infinite-set enumeration. X05 unions take place in the actual common ambient; union with an included subset gives the whole ambient, while mixing unrelated element types requires an admitted common object.

## Version 5

**Required use and dependencies.** differentials.cas, calculus.cas and spike/calculus-series.cas I/L cases. Requires actual polynomial module and derivative of Modules@1, its constant kernel subobject, Algebras coefficient structure, and selected convergence refinements.

**Selected computation.** Use QQ[x].derivative() and .integral() for polynomial coordinate operations; retain the actual differential and fibre of the derivative, not merely its coordinate. Reuse backends/sage_symbolic.py's function_of/binder construction for elementary analytic expressions. At the admitted exact symbolic integral/limit domain select the existing SymPy algorithm explicitly in Sage's integrate(f,t,a,b,algorithm='sympy') and limit(f,t=a,algorithm='sympy') interfaces, supplying the actual direction/domain of approach, including both sides when required. This retains the existing SR function representation and its algebraic-parent boundary, while using the same symbolic engine as the selected set expression computations. See the comparison below for alternative algorithms and their output limitations. An unevaluated result is not the requested exact value; neither a numerical integral nor a formal Laurent truncation substitutes for the exact analytic result. Series construction is at @6.

**Original X08 and X17 analytic questions.** Use the existing actual symbolic function path and its native application and limit; [Sage expression arctan](https://doc.sagemath.org/html/en/reference/calculus/sage/symbolic/expression.html) and SymPy atan are native functions, not additional backend types. On the stated real branch arctan is continuous at zero and arctan(0)=0, giving the independent limit. Reciprocal evaluation retains its nonzero domain. X14's affine or nonlinear binder is an ordinary Sets map when that is its selected domain; a linear-map reading requires actual linearity. X15's relative affine scheme uses the existing polynomial coefficient map and Spec, not a dimension method on a scalar. This interprets the recorded source questions through the same actual map and function interfaces.

## Version 6

**Required use and dependencies.** series.cas, RX09 and spike/calculus-series.cas E10/Q02; actual successor term family, selected summability, Taylor coefficients and coefficientwise inclusion/truncation. Depends on Rings@3, CommutativeRings@2 and HausdorffTopologicalCommutativeMonoids@0.

**Selected computation.** Sage LazyPowerSeriesRing(R,'t')(callable,valuation=0), coefficient(n), truncate(n) and change_ring are documented [lazy-series calls](https://doc.sagemath.org/html/en/reference/power_series/sage/rings/lazy_series.html). A finite observation in R[[t]]/(t^n) uses those coefficients and the actual quotient map; O(t^n) alone is not an exact series. RX09 support has a single contributing degree per term; compute its coefficient via that declared support, not finite sampling as proof of summability. Exact Taylor coefficients for exp/sin use their admitted derivative/formula; no arbitrary equality of lazy streams.

The historical X18 coefficient request is an observation of the actual sine Taylor coefficient map at degree 39; the value is −1/39!, not limited by a native display or truncation prefix. The coefficient callable supplies that value without enumerating the full series. Preserve the original FR-010 arbitrary admitted finite-degree observation requirement.

## Prior comparative investigation

The following is the retained historical comparison from the preceding specification. The concrete decisions for the revised workload versions are above.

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
| **Julia 1.12.7** ([Base collections](https://docs.julialang.org/en/v1/base/collections/), [Catlab categorical algebra](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/)) | Native `Set{String}`, equality, membership, set algebra and `Iterators.product` passed. Oscar is installed. Catlab supplies finite-set morphisms and actual limit/colimit cones and universal maps; it is a genuine alternative to the already maintained Sage Extensions selected diagram constructions. Catlab and Combinatorics.jl were absent from the active load path, so their execution was not part of these checks. The initial concrete domain is already covered by Sage-family calls; reuse the maintained Sage Extensions selected diagrams first; CAP/Catlab are alternative realizations for a demanded shape not supported there, retaining the actual identifications of labeled sets with its finite representatives. |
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

## Comparative selection: symbolic sets, calculus and series

The finite-set comparison above remains the basis for @0–2. For @3–4 arithmetic and algebraic roots, see [Rings](../020-rings/research.md#comparative-selection-arithmetic-polynomials-and-coordinate-maps) and [Fields](../023-fields/research.md#comparative-selection-field-presentations-and-exact-algebraic-points). The genuinely different domains in @4–6 require their own engine comparison. The source questions include the even progression, image of negation, square-even predicate, polynomial-root support and the two normalized primitive fibres, the sinc limit at zero, the reciprocal limit at infinity, the two definite integrals, and exact Taylor and successor coefficient families. A finite set/graph implementation does not thereby implement any of these infinite objects.

| Candidate | Symbolic-set and analytic interfaces | Exact coefficient family |
| --- | --- | --- |
| SageMath / passagemath | Native concrete sets and arithmetic parents, Sage SR expressions, existing sage_symbolic.py function_of and binder calls. [Calculus](https://doc.sagemath.org/html/en/reference/calculus/sage/calculus/calculus.html) and [integration](https://doc.sagemath.org/html/en/reference/calculus/sage/symbolic/integration/integral.html) expose selectable native algorithms. The native expression representation and coefficient maps are already used by the leaf. The symbolic set representation alone is not sufficient for arbitrary extensional equality. | [LazyPowerSeriesRing](https://doc.sagemath.org/html/en/reference/power_series/sage/rings/lazy_series.html) accepts a coefficient callable and valuation; exact coefficient indexing and truncation preserve the requested formal quotient observations. Ordinary precision-bearing PowerSeriesRing values have different semantics. |
| SymPy | [Sets](https://docs.sympy.org/latest/modules/sets.html): Range, ImageSet, ConditionSet, contains, set algebra. [Calculus](https://docs.sympy.org/latest/tutorials/intro-tutorial/calculus.html), [integration](https://docs.sympy.org/latest/modules/integrals/integrals.html): diff, limit, integrate with actual domain and conditions; an unevaluated Integral is possible. A direct limit call has a direction convention that must be explicitly compared with the intended two-sided limit. Use exact arithmetic and actual selected expressions, not printed expression equality. | SymPy series and its formal series/sequences can represent prescribed coefficient formulae. A finite expansion plus O is not an exact full series or a proof of the admitted t-adic summability. The existing Sage lazy-series parent already composes with the selected ring, coefficient and truncation maps. |
| Symox | [Symbolic sets at e8d05c73](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md) implements Range/Integers images, native ImageSet and ConditionSet, finite structural powerset and tagged union. Its finite powerset enumeration has a 16-element base limit; undecidable and infinite queries retain limitations. [Polynomial and calculus-related domains](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/polynomials.md) include exact isolation, differentiation/integration and rational definite integrals with pole checks. [Implementation notes](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/api-implementation.md) distinguish API surface from algorithm/domain coverage. | Substantial symbolic alternative, not excluded by its implementation language. A compatible name for series or a finite Laurent expansion is not evidence of the required arbitrary-demand exact coefficient map with the chosen ring and actual truncation morphism. |
| Sagebrush | [Expression implementation at 2de564fb](https://github.com/sagemathinc/sagebrush/blob/2de564fb314dc3eb2c63d9b87864f3a3803ed4a7/lib/_sage_expr.py) implements diff, limit, integrate, series and polynomial/algebraic computations; see exact scalar/field comparisons for the latter. This makes it a candidate for elementary closed expressions, despite the finite-map limitations of the earlier released package. | [Series implementation](https://github.com/sagemathinc/sagebrush/blob/2de564fb314dc3eb2c63d9b87864f3a3803ed4a7/lib/_sage_series.py#L619-L665) stores a finite coefficient list, valuation and precision, and compares at common precision. This interface is not the arbitrary callable infinite coefficient family required by @6. |
| Symplex | [Sets and logic](https://github.com/cgorski/symplex/blob/e70d9464f417afa7963de4b0ef055dfea2acc85c/book/src/guide/sets-and-logic.md) supports finite sets, interval algebra and partial subset decisions. [Calculus](https://github.com/cgorski/symplex/blob/e70d9464f417afa7963de4b0ef055dfea2acc85c/book/src/guide/calculus.md), [definite integration](https://github.com/cgorski/symplex/blob/e70d9464f417afa7963de4b0ef055dfea2acc85c/book/src/guide/definite-integration.md) supply native exact symbolic operations and fallible variants. Its [documented limitations](https://github.com/cgorski/symplex/blob/e70d9464f417afa7963de4b0ef055dfea2acc85c/book/src/reference/known-limitations.md) distinguish a failed computation from an actually divergent integral and describe numerical error issues. Exact domain observations must be retained, rather than treating its numerical evaluation as proof of an exact value or convergence. | Finite Taylor/Laurent observations are available; no demonstrated selected ring/series/callable/coefficient/truncation pipeline replacing the existing Sage one for the required full series. |
| Maxima / FriCAS / Giac | Real native symbolic integration, differentiation and limit alternatives, already accessible from the Sage expression adapter with explicit algorithm selection (see Sage calculus/integration manuals above). Their expressions and assumptions are not a separate mathematical semantics. They can supply particular exact elementary results, but the present elementary workload does not require a new provider or a general indefinite-integral search; the polynomial primitive coset is a different operation. | A symbolic series expansion at specified order is a finite observation; use the same selected exact series construction. |
| Julia / Nemo / Oscar, GAP, Macaulay2, Singular, FLINT, PARI | Exact polynomial/field operations cover the algebraic parts (Rings/Fields/Ideals comparisons). Nemo/AbstractAlgebra have precision-bearing power-series rings and PARI/FLINT finite-precision series; the polynomial module or group algorithms do not implement arbitrary analytic real-function equality or integration. Catlab provides actual finite diagrams, not the infinite symbolic predicate domain. | Retain the exact coefficient family and its ring in the selected lazy-series implementation rather than identifying finite-precision series with full series. |
| mpmath / numerical quadrature, Arb | Numerical evaluation may support a specified approximation operation; interval/ball bounds must satisfy its actual inequality and preserve the original exact point. It cannot supply the exact integral or limit as an approximation masquerading as equality. | Numeric Taylor coefficients are not the rational/exact coefficients required by the admitted examples. |

**Decision for @4.** Use the existing Sage exact algebraic parent and polynomial operations, and SymPy's native symbolic sets for the admitted Range/ImageSet/ConditionSet computations. For the even-image comparison use the actual negation map and for the square-even predicate the integer divisibility relation; for a root support retain the multiplicity-bearing roots before taking the finite extent. This uses native exact operations and formal domain consequences, not a generic symbolic equality solver. Symox is an alternative representation of symbolic sets, but its documented domain limits and the existing SymPy boundary give no demonstrated reduction in adapter work here. Symplex's interval/finite-set operations do not establish this complete continuation.

**Decision for @5.** The polynomial primitive fibre is computed by the polynomial antiderivative and its actual constant kernel, not by a transcendental integrator. For the elementary analytic operations already represented by sage_symbolic.py, retain its actual function and endpoint path and use Sage's explicit SymPy algorithm (which also composes with the selected symbolic sets). Maxima, FriCAS and Giac are genuine alternatives through the same native interface; a migration of the symbolic representation or an algorithm cascade is not needed for these prescribed elementary functions. For instance the exact sine integral has the continuous primitive -cos(t), the polynomial primitive is t^3/3, and sinc uses the admitted limit at zero. These are mathematical requirements, not extrapolations to arbitrary expressions, and do not authorize replacing the native operation by hard-coded answers. Nonconvergent sine is outside the admitted convergence domain. No comparative runtime claim is made.

**Decision for @6.** The existing Sage lazy coefficient interface is the one that directly consumes the selected ring and exact callable. RX09's successor terms and the n^2 t^n series require coefficient extraction on demand and the actual map to any finite truncation. The exp and sin Taylor series retain their exact coefficient families. Construct the lazy series via the coefficient callable; do not send a truncated list to another engine and identify it with the full series. Other finite-precision native power-series kernels may compute the observation after the quotient map, not replace the exact object. See HausdorffTopologicalCommutativeMonoids for the summability domain.

## Foundational finite construction calculus

The source requirement is the actual finite product, coproduct, equalizer, coequalizer and diagram calculus, not only apex cardinalities. It comes from the original finite diagrams and [Sage construction workload](https://github.com/dzackgarza/lean-cas-dsl/issues/23), and the existing [small diagram test sources](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_limits_and_colimits_of_small_diagrams_of_sets.sage) and [equalizer/coequalizer test sources](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_equalizers_and_coequalizers_of_finite_sets.sage).

| Candidate | Concrete interface and dependent results |
| --- | --- |
| Sage native / passagemath | FiniteSetMaps(A,B).from_dict, products and tagged disjoint unions give actual maps and projections; the category interfaces alone do not supply a general diagram solver. |
| Sage Extensions | [selected construction API](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/abstract_categories/cat.py): pullback_construction(f,g), equalizer_of_family_construction(fs), coequalizer_of_family_construction(fs), Limits(shape).construction(diagram) and the corresponding colimit construction. [Sets implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/sets/set_categories.py) implements selected products, coproducts, equalizers and coequalizers with SelectedLimitConstruction or SelectedColimitConstruction, retaining diagram, cone/cocone and factorizer. [diagram construction implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/abstract_categories/products.py) supplies the generic diagram machinery. |
| GAP CAP | [FinSetsForCAP](https://homalg-project.github.io/FinSetsForCAP/doc/chap1_mj.html) provides FinSet, MapOfFinSets, fiber products, pushouts, projections and injections; [FunctorCategories](https://homalg-project.github.io/CategoricalTowers/FunctorCategories/doc/chap1_mj.html) provides finite-category diagram machinery. Needs explicit label-to-skeleton comparison and transport of every leg. |
| Julia Catlab | [Categorical algebra](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/) provides finite diagram limits/colimits and native finite functions. Also needs label comparison and transport of legs and mediators. |
| SymPy / Symox / Sagebrush / Symplex | Native finite sets and relations support extents and graph operations; the previously inspected interfaces do not supply the selected cone/factorizer protocol. Their arithmetic and symbolic domains remain independent choices. |

**Decision.** Reuse the existing Sage Extensions selected constructions first, not a new finite-diagram implementation or a second engine merely to obtain the same cones. Transfer the selected diagram and its actual map representations, return object(), the actual cone/cocone and the universal factorization; retain the comparison to the public formal construction. Use native CAP or Catlab operations for an actual supported shape missing from that interface, with the explicit finite-set comparison. Neither an apex alone nor a cardinality is the returned limit. For a selected equivalence relation use the coequalizer of its two projections and its descent, not an enumeration-selected representative. The native wide parallel-map routines require a nonempty family; empty diagrams instead use the selected terminal/initial or discrete product/coproduct construction, as dictated by the shape.


### Roots, support and occurrence multiplicity

The original spike's [multiplicity test](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L431-L461) requires both roots of (x−1)² to occur and explicitly rejects equality of that multiset to the simple singleton. The existing formal root-support morphism is the composite of Mathlib Polynomial.roots and Multiset.toFinset. It must not change the original root method's result type. For a finite multiset M, the occurrence object has a finite disjoint union of count(M,x)-element fibres over the support; its cardinal is the sum of these counts, hence Multiset.card. The underlying image is its root support. The finset inclusion into multisets gives multiplicity one on its support and zero elsewhere, so comparisons to simple set literals do not discard multiplicities. For the fixed composed cubic the three roots are distinct, so both the support and occurrence folds have the displayed sum and product.

The native exact polynomial root binding must obtain the root/exponent pairs, not Sage's multiplicities=False option. Sage/Passagemath Polynomial.roots (ring=selected_parent, multiplicities=True) gives those pairs. SymPy Poly.ground_roots gives a root-to-multiplicity dictionary over its coefficient domain; all_roots gives algebraic roots with repetition over an extended domain, which cannot silently replace the own-ring operation. FLINT fmpz_poly/fmpq_poly roots return roots and multiplicities over their corresponding rings; polynomial factorization in Oscar/Nemo and Macaulay2 gives exponent data, and the degree-one factors in the selected field supply the root values. Symox's and Symplex's selected exact polynomial factorization outputs likewise need their actual coefficient-domain/root comparison, not a count inferred from degree. These are the same exact coefficient parents and conversions compared in [Rings](../020-rings/research.md) and [Fields](../023-fields/research.md); the native selected Sage factor/root path already retains the needed exponents. The simple multiset inclusion, support, count, occurrence set and folds are actual mathematical maps on that output. No new solver or duplicate root engine is needed.
