# additive magmas — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 additive flip and RX05 actual additive carrier route. Requires Magmas@0 and Sets@0.

**Selected computation.** Use the GAP table implementation of Magmas for the selected addition, with the same explicit role/label comparison; use Sage native + on scalar/module parents. No separate computational tree algebra or additive CAS.

## Choice of native realization

The additive role of a supplied table is the same table with its selected operation role, not a second arithmetic backend. Native ring/module addition retains the actual scalar/module carrier. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
