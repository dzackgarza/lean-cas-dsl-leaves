# additive monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 additive zero, RX05, vector zero/addition and spike M12 finite sum. Depends on AdditiveSemigroups@0 and selected scalar/module objects.

**Selected computation.** Use GAP MonoidByMultiplicationTable for finite additive tables via actual role transport, Sage zero() and + for native ring/vector parents, with finite fold at the actual additive parent. Retain the chosen additive zero, including rank-zero vectors.

## Choice of native realization

Unit and repeated addition of the selected table or ring/module carrier are computations on the same native objects, with the actual additive role. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
