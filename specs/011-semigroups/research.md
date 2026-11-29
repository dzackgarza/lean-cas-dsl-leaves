# semigroups — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0.cas left-zero semigroup and negative/nonassociative-semigroup.cas, actual forgetful action to Magmas.

**Selected computation.** GAP SemigroupByMultiplicationTable and IsAssociative; [ch.51](https://docs.gap-system.org/doc/ref/chap51.html) returns failure for nonassociative tables. Preserve the selected labels and map. Ordered nonempty fold composes the native multiplication using the admitted associativity law. No general Green relations/congruence search needed by the initial workload.

## Choice of native realization

The left-zero table and its associativity refinement use the same GAP element multiplication and selected labels, so a second semigroup representation or completion algorithm is not a required computation. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
