# semigroups — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0.cas left-zero semigroup and negative/nonassociative-semigroup.cas, actual forgetful action to Magmas.

**Selected computation.** GAP SemigroupByMultiplicationTable and IsAssociative; [ch.51](https://docs.gap-system.org/doc/ref/chap51.html) returns failure for nonassociative tables. Preserve the selected labels and map. Ordered nonempty fold composes the native multiplication using the admitted associativity law. No general Green relations/congruence search needed by the initial workload.

## Choice of native realization

The left-zero table and its associativity refinement use the same GAP element multiplication and selected labels, so a second semigroup representation or completion algorithm is not a required computation. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.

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

The [GAP FreeSemigroup interface](https://docs.gap-system.org/doc/ref/chap51.html) gives the native positive-rank free semigroup, and [associative word representations](https://docs.gap-system.org/doc/ref/chap37.html) give LetterRepAssocWord and AssocWordByLetterRep. Use actual generator indices and their inverse comparison, not printed words. The nonempty product of the specified target images is the unique homomorphism with those images, by induction on length. Relabeling followed by flattening equals flattening followed by relabeling; the quotient from binary trees is the free associative comparison. For empty S retain the actual empty semigroup if admitted rather than inventing a generator.

Sage's native free-word implementations and GAP's actual positive-rank constructor both supply word concatenation; the existing GAP table/semigroup path and structured word conversion allow the same native generator map to act on the selected finite target without building a string parser. libsemigroups-backed finite/presented semigroup algorithms are useful for relation quotients, but no extra rewriting system is needed for a free word. The alternatives in [Magmas research](../010-magmas/research.md) supply no additional required nonempty-word interface. Select the existing GAP word path for this domain.
