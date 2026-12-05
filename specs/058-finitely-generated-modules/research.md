# finitely generated modules — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** #7 M finite generated but with torsion, explicit generator and presentation examples; required by ideal generation.

**Selected computation.** Use actual finite free-cover witness and native image/quotient of finite generator family; if a selected generating family is demanded choose native gens of the actual image/quotient and retain the augmentation. For admitted exact polynomial modules use the existing Sage Extensions chosen presentation and its actual Singular-backed submodule maps. Finite generation is not finite cardinality or basis selection.

## Choice of native realization

Finite generation and a chosen generating cover use the actual augmentation of the selected presentation; a second native module representation would have to carry that same map. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
