# magmas — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0.cas nonassociative flip, actual multiplication and GroupMap; prerequisite of all selected multiplicative structures.

**Selected computation.** GAP MagmaByMultiplicationTable(A), MagmaElement(M,i), native product and MultiplicationTable; retain bijection from finite labels to indices. GAP [ch.35](https://docs.gap-system.org/doc/ref/chap35.html) documents exact table semantics. A supplied hom's map equation is checked by finite actual operations, not a search for all magma homs. Use native scalar-parent multiplication when forgetting a ring. A permutation group or associative semigroup is not a representation of the specified nonassociative multiplication. The relevant alternatives and their native table interfaces are compared below. No Semigroups package dependency for basic tables.

## Comparative selection: arbitrary multiplication tables and their refinements

The nonassociative flip in algebra-v0.cas deliberately distinguishes an arbitrary binary operation from a semigroup. The next interfaces need its actual label-to-element comparison, multiplication, left-zero semigroup, unit and inverse in admitted group tables, and the underlying structure maps. They do not require a finite presentation completion procedure.

| Candidate | Native realization and relevance |
| --- | --- |
| GAP | [Magmas §35.3](https://docs.gap-system.org/doc/ref/chap35.html) accepts an arbitrary finite multiplication table using MagmaByMultiplicationTable; MagmaElement and MultiplicationTable retain the index correspondence. MagmaWithOneByMultiplicationTable and MagmaWithInversesByMultiplicationTable check the further properties; [Semigroups and Monoids](https://docs.gap-system.org/doc/ref/chap51.html) provide table constructors and AsSemigroup/AsMonoid. The manual explicitly demonstrates AsGroup on the same table magma. |
| SageMath / passagemath | [Category and monoid interfaces](https://doc.sagemath.org/html/en/reference/categories/index.html) include the underlying algebraic structures; native scalar-parent multiplication already implements ring-induced monoids. For this arbitrary supplied table one can use GAP through existing libgap bindings, with a native label map. There is no need to author a separate Sage magma multiplication algorithm. |
| Julia/Oscar | Oscar GAP objects wrap actual GAP objects; native GAP calls also available via GAP.jl. The mathematical algorithm for the table is GAP's, not a distinct Julia algorithm. Julia's abstract ring/monoid operations do not by themselves turn a nonassociative table into a semigroup. Native Oscar representations are appropriate for groups already produced by its lattice operations. |
| libsemigroups / libsemigroups_pybind11; GAP Semigroups package | [libsemigroups](https://libsemigroups.github.io/libsemigroups/) supplies finite semigroup enumeration, Froidure-Pin and congruence/presentation algorithms; [Semigroups](https://semigroups.github.io/Semigroups/) supplies further native algorithms. These require the associative domain. The small admitted table constructors in GAP core do not require those additional packages, and the initial actual workload is a supplied table, not a generated semigroup enumeration. |
| SymPy, Symox, Sagebrush, Symplex | Permutation and matrix group multiplication, scalar/polynomial multiplication and finite sets are useful on their respective domains (see Groups and Rings). An associative operation on matrices or permutations is not a realization of the nonassociative flip. No applicable arbitrary table-magma constructor was established in the inspected native APIs of these libraries; this is a bounded source finding, not a prohibition on their use. |
| Macaulay2, Singular, PARI, FLINT, Catlab/CAP | Ring/module multiplication, finite-set functions or categorical composition address different domains. Applying one of those native operations to encode the arbitrary table as an associative operation would change the mathematics. The required actual binary table and its refinement are directly supplied by GAP core. |

Select the GAP table constructors and the same actual labeled elements for the Magmas, Semigroups and Monoids computation. For additive-role wrappers use that same table when the selected additive structure is a supplied arbitrary table, and native ring/module addition when forgetting a ring or module. Do not build a general-purpose finite algebra library or require the GAP Semigroups package just to compute these initial operations. See [Groups](../013-groups/research.md#comparative-selection-group-objects-maps-and-actions) for the non-table group computations.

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

## Finite-generator free objects

The native [GAP FreeMagma example and word APIs](https://docs.gap-system.org/doc/ref/chap36.html) distinguish nonassociative words, expose GeneratorsOfMagma and MappedWord, and transport the actual tree by ExtRepOfObj/ObjByExtRep. Choose a bijection from the finite mathematical S to the native generator family; display names are not identities. This realizes the free extension by evaluating each leaf at the supplied image and each node by the target multiplication. Induction on the tree proves existence, uniqueness and compatibility with relabeling. The empty magma, where admitted, is the empty carrier with its unique binary map, not a call to a native positive-rank constructor.

Compare [Sage's example FreeMagma](https://doc.sagemath.org/html/en/reference/categories/sage/categories/examples/magmas.html), whose string-based example element model is not an interface to arbitrary selected generator labels and dependent tree maps. GAP's actual external tree representation and word-map action remove the need for such a parser. The [finite-table comparison](#comparative-selection-arbitrary-multiplication-tables-and-their-refinements) remains relevant for target evaluation. SymPy's associative symbolic products, Oscar's group word interfaces and Macaulay2's associative free algebras do not preserve nonassociative tree shape; Sagebrush, Symox and Symplex's expression systems do not establish this universal free magma. CAP's categorical constructions can operate on a supplied category; they do not supply a new native tree evaluator here. Use GAP's existing nonassociative word interface with the selected target native operation, not new mathematical computation in the kernel.
