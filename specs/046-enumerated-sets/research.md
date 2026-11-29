# enumerated sets — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike/enumeration N25 chosen integer/rational ranking, finite graphs/positions, negative unselected-enumeration. Requires Sets@0/2 and actual ranking definition.

**Selected computation.** Use native Sage FiniteSetMaps/finite labeled index maps for supplied finite ranking. For named integer/rational rankings evaluate the actual Mathlib Denumerable equivalence (or verified equivalent native ranking implementation), not default Sage iteration order. Sage rank/unrank on a chosen enumerated parent is appropriate only after comparing that ordering. Retain actual encoder and inverse with realized-position subtype.

## Version 1

**Required use and dependencies.** spike finite progressions and calculus normalized primitive singleton.

**Selected computation.** Use actual supplied selected finite progression index/decoder and selected singleton point; native finite Set/map operations preserve that point. Countably infinite progression uses its actual chosen index map. Do not choose a different primitive or ranking just to fit native iteration.

## Choice of native realization

The chosen ranking and unranking must compare to the actual mathematical enumeration, not the arbitrary iteration order of an alternative finite-set library. Reuse the selected labeled map representation and exact declared integer/rational ranking. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-engine-selection); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
