# monoids — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebra-v0 unit/product/forget, numbers/fractions/inverses and B0 units.rationals.three_inverse. Requires Semigroups@0, selected Groups@0 units and Rings@0/1.

**Selected computation.** GAP MonoidByMultiplicationTable, One and native positive/zero powers on table objects ([ch.51](https://docs.gap-system.org/doc/ref/chap51.html)); use Sage native multiplication, one(), powers and is_unit/inverse_of_unit on exact scalar/matrix parents where documented. Retain the actual unit inclusion, and use GAP unit-group/maps for the selected finite residue groups (gap_groups.py). The higher finite-fold operation uses those same calls, not a new monoid hierarchy.

## Choice of native realization

The actual unit of a supplied table uses the same native table refinement. For scalar-induced monoids the chosen unit/power and unit inclusion belong to the native parent already selected in Rings. The concrete alternative implementations, input domains, native results and selection are compared in [010-magmas research](../010-magmas/research.md#comparative-selection-arbitrary-multiplication-tables-and-their-refinements); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
