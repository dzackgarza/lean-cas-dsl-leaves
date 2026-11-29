# magmas — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0.cas nonassociative flip, actual multiplication and GroupMap; prerequisite of all selected multiplicative structures.

**Selected computation.** GAP MagmaByMultiplicationTable(A), MagmaElement(M,i), native product and MultiplicationTable; retain bijection from finite labels to indices. GAP [ch.35](https://docs.gap-system.org/doc/ref/chap35.html) documents exact table semantics. A supplied hom's map equation is checked by finite actual operations, not a search for all magma homs. Use native scalar-parent multiplication when forgetting a ring. SymPy permutation groups and numeric Rust libraries cannot represent the supplied nonassociative operation. No Semigroups package dependency for basic tables.
