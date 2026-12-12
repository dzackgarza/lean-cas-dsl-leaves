# monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 unit/product/forget, numbers/fractions/inverses and B0 units.rationals.three_inverse. Requires Semigroups@0, selected Groups@0 units and Rings@0/1.

**Selected computation.** GAP MonoidByMultiplicationTable, One and native positive/zero powers on table objects ([ch.51](https://docs.gap-system.org/doc/ref/chap51.html)); use Sage native multiplication, one(), powers and is_unit/inverse_of_unit on exact scalar/matrix parents where documented. Retain the actual unit inclusion, and use GAP unit-group/maps for the selected finite residue groups (gap_groups.py). The higher finite-fold operation uses those same calls, not a new monoid hierarchy.

## Choice of native realization

The actual unit of a supplied table uses the same native table refinement. For scalar-induced monoids the chosen unit/power and unit inclusion belong to the native parent already selected in Rings. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.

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

For the same selected finite generator index, [GAP FreeMonoid](https://docs.gap-system.org/doc/ref/chap51.html) supports nonnegative rank and the [native associative word representation](https://docs.gap-system.org/doc/ref/chap37.html); the empty word is its actual identity. [Sage FreeMonoid](https://doc.sagemath.org/html/en/reference/monoids/sage/monoids/free_monoid.html) provides a real alternative on this domain, including indexed generator/exponent representations. Both can implement the required lift by evaluating the ordered product of the actual target generator images, and the unit case by its identity. Select GAP in the existing finite algebraic table path because it shares the same native word/generator machinery with free semigroups and groups, not because of a language preference. When a selected Sage monoid already owns the source and target, retain its native word and generator map rather than translating solely to dispatch GAP. The empty-index case has exactly one word. These constructions do not require enumerating all words. The associativity proof is induction on concatenation; the unit follows from empty product.
