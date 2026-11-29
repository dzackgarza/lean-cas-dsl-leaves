# free modules — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** original module_methods/category_examples free vs torsion presentations, actual finite free scalar/module constructions; needed by basis and matrix comparison.

**Selected computation.** Formal freeness property on a named FreeModule; for finite presented PID examples use actual Smith presentation and relation/torsion comparison (Modules@1/2). Select basis through IndexedBasedModule only on admitted free domain; reuse Sage Extensions finite presentation engine. A module of finite rank need not be free, so native rank is not the freeness decision.

## Choice of native realization

Freeness and basis-selection use the actual admitted presentation or free-module parent; a raw numerical rank cannot implement this property. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
