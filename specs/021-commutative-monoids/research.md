# commutative monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** finite products over scalar/root sets in spike/finite-sets and composed.cas; integer gcd/divisibility in factorization and ideal-generators.

**Selected computation.** Use native multiplication/prod and unit in selected commutative parent; for principal ideals use the actual Ideal(ℤ) construction with native normalization (Ideals@0). Where polynomial divisibility gcd is needed, use p.gcd(q) on its admitted UFD/exact domain as a realization of the divisibility-order meet (gcd-monoid meaning), not the definition or a generated-ideal solver; normalization selects a representative of the meet class, and the ideal-generator comparison holds only on the appropriate Bézout/principal-ideal domain (gcd(2,x)=1 in ℤ[x] while (2,x) is proper with quotient 𝔽₂). The finite commutative fold is distinct from a binary variadic convention.

## Choice of native realization

The finite multiplicative folds and selected polynomial divisibility use the same actual scalar and polynomial parents. Principal-generator gcd also requires the ideal comparison in Ideals. The concrete alternative implementations, input domains, native results and selection are compared in [020-rings research](../020-rings/research.md#comparative-selection-arithmetic-polynomials-and-coordinate-maps); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.

## Basic categorical constructions

These small finite-table domains require actual products, equalizers, subobjects
and compatible-relation quotients in addition to scalar evaluation. Use the
selected native finite table and map representation; for a given relation use
the finite quotient and evaluate the operation descended from the source's public operation on its classes.
The compatibility equations guarantee independence of representatives.
For product/equalizer use the actual selected finite-set cone. Define the
product operation componentwise from each factor's public operation and the
cone's projections/pairing; restrict the operation along the equalizer
inclusion. The admitted structure equations make the projection or inclusion
operation-preserving. These are public parameterized construction APIs, not
projections recovered from an arbitrary carrier or its initialization history. For generated closures
use the native engine's generated submagma/subsemigroup/submonoid operations
where exposed; on an explicitly finite table the least closed subset is
the closure under the already selected table operations, including constants.
This is a composition of existing operations, not a new general congruence
solver or a new table engine. Compare the GAP table APIs and alternatives in
[Magmas](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements).
For an operation obtained from a ring or module by the declared public
forgetful API, bind that selected native parent's actual operation and
corresponding subobject/quotient machinery. Native class placement supplies
no additional mathematical operation or source-domain guarantee.

The native [Sage FreeAbelianMonoid](https://doc.sagemath.org/html/en/reference/monoids/sage/monoids/free_abelian_monoid.html) retains exponent coordinates on its actual generators. A generator-family map sends an exponent vector to the product of the selected images with those exponents. These are precisely the multiplicities of the finite multiset, and the unit and functor equations follow from commutativity. GAP's ordinary FreeMonoid retains order, so using only that word multiplication without the actual commutative comparison would be incorrect; its native word quotient can instead impose pairwise commutators. For the admitted finite free commutative domain choose Sage's native exponent presentation, avoiding general relation rewriting and retaining the comparison from words. It uses the existing selected finite index and coefficient/monoid maps, not a new formal type of exponents.
