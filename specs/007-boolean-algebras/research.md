# boolean algebras — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v1 and finite_sets.cas: power object, union/intersection/difference/subset. Requires Sets@1, Subobjects(Sets)@0.

**Selected computation.** Use Sage native Set union/intersection/difference/symmetric_difference and issubset; complement is the actual ambient minus the subset. Subsets gives power enumeration; no arbitrary finite Boolean-algebra atom algorithm is needed for these power-object consumers. SymPy has symbolic Boolean and set operations but does not add a needed map representation here.

## Version 1

**Required use and dependencies.** spike finite_sets, functions, ellipses and primitive/root subsets; requires Sets@4, Subobjects@2.

**Selected computation.** Use the same operations on finite subsets in named ambient domains and SymPy Union/Intersection/Complement/SymmetricDifference for admitted symbolic families. Preserve actual ambient even when the subset happens to be finite. [Sets reference](https://docs.sympy.org/latest/modules/sets.html).

## Choice of native realization

The Boolean operations of the admitted power objects are the selected native set operations on the same ambient; a general Boolean-function algebra or truth-table backend would not remove any of those actual subset/map computations. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
