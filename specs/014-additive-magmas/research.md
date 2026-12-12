# additive magmas — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 additive flip and RX05 actual additive carrier route. Requires Magmas@0 and Sets@0.

**Selected computation.** Use the GAP table implementation of Magmas for the selected addition, with the same explicit role/label comparison; use Sage native + on scalar/module parents. No separate computational tree algebra or additive CAS.

## Choice of native realization

The additive role of a supplied table is the same table with its selected operation role, not a second arithmetic backend. Native ring/module addition retains the actual scalar/module carrier. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.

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

The [native free-object comparison](../010-magmas/research.md) applies to this counterpart by the actual additive/multiplicative equivalence. Reuse the same native word/tree or finite family operations and retain the transported maps and endpoint structures. Do not create a separate additive algorithm or identify the two roles in the catalogue.
