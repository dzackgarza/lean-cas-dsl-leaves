# countable sets — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets.cas and spike enumeration N26 cardinality of naturals, rationals, polynomial/vector carriers and finite residues. Depends on Sets@2/3 and Cardinals@1.

**Selected computation.** Use native Sage named parents and finite-cardinality routines; countability/infinite evidence comes from the actual admitted theorem (e.g. polynomial finite sequences over Q); do not attempt to enumerate them or infer countability of all Infinity parents. Finite/countable comparison and forgetful action are formal. A chosen enumeration is separate and belongs to EnumeratedSets.

## Choice of native realization

The countability comparison is the actual named domain and its declared countability; use the native parent for its operations, not a backend Infinity marker or finite approximation to the set. The concrete alternative implementations, input domains, native results and selection are compared in [003-cardinals research](../003-cardinals/research.md#comparative-selection-cardinal-versus-enumeration); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
