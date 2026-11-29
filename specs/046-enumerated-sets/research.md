# enumerated sets — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike/enumeration N25 chosen integer/rational ranking, finite graphs/positions, negative unselected-enumeration. Requires Sets@0/2 and actual ranking definition.

**Selected computation.** Use native Sage FiniteSetMaps/finite labeled index maps for supplied finite ranking. For named integer/rational rankings evaluate the actual Mathlib Denumerable equivalence (or verified equivalent native ranking implementation), not default Sage iteration order. Sage rank/unrank on a chosen enumerated parent is appropriate only after comparing that ordering. Retain actual encoder and inverse with realized-position subtype.

## Version 1

**Required use and dependencies.** spike finite progressions and calculus normalized primitive singleton.

**Selected computation.** Use actual supplied selected finite progression index/decoder and selected singleton point; native finite Set/map operations preserve that point. Countably infinite progression uses its actual chosen index map. Do not choose a different primitive or ranking just to fit native iteration.

**Native product ranking.** The existing [Sage Extensions product ranking](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/sets/set_categories.py#L5620-L5736) computes both `position_of` and `point_at` and returns their actual ranking isomorphism. It uses mixed radix for finite factors and total-rank weak compositions in lexicographic order for countable factors. The finite case follows by the unique radix expansion of an index below the product of the factor cardinalities; an empty factor makes the product empty, and the empty product has cardinal one. In the denumerable case with positive finite arity, each total rank has finitely many tuples and every tuple occurs once. Use this implementation with the actual selected factor rankings and finite index ranking, rather than a Sage/SymPy product iterator whose order is not the specified inverse pair. If the selected Mathlib ranking differs from a native factor's order, use the actual selected factor equivalence as the ranking input. Transport the selected native product maps through the actual basis comparison of [054-based-module](../054-based-module/spec.md), not a fresh module enumeration. In particular 42 in radix 5 at arity three has digits (1,3,2); the fourth zero-based position in the diagonal ranking of two integer factors has factor ranks (1,1). For the selected integer ranking 0,-1,1,… this gives (-1,-1). These are the literal continuation questions in #10. No general infinite enumeration algorithm or implicit choice is licensed.

## Choice of native realization

The chosen ranking and unranking must compare to the actual mathematical enumeration, not the arbitrary iteration order of an alternative finite-set library. Reuse the selected labeled map representation and exact declared integer/rational ranking. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-engine-selection); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
