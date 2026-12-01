# subobjects sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0/v1 membership, equality, union/intersection: actual subset extent and inclusion. Requires Sets@0/1 and Core(Subobjects)@0.

**Selected computation.** Reuse Sage Set on decoded values, native intersection/union and the inclusion map from actual extent to ambient; equality/containment compare images in that ambient. No duplicate CAS hierarchy for mono arrows.

## Version 1

**Required use and dependencies.** RX02 direct image under reversal and finite pullback; requires Sets@2.

**Selected computation.** Use native finite maps, Set membership, direct image by application and inverse-image filtering on the actual finite domains; retain the square and restriction map.

## Version 2

**Required use and dependencies.** functions/ellipses/differentials and spike roots/primitive cosets plus #7 infinite-image equality.

**Selected computation.** Use selected SymPy symbolic domains in Sets@4 and Sage exact polynomial/module subobjects; the equality of rational spans is not equality of integral images. Actual source predicate and inclusion are retained. The exact affine integer image/preimage and containment calculation is the existing integer congruence specialization in [Sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); use those same native integer calls rather than relying on undecided ImageSet inclusion or separate symbolic predicate implementations. No general symbolic subset decision beyond the specified domains.

## Choice of native realization

The actual subobject retains its inclusion in the same ambient. Concrete finite images use the chosen native maps/sets; symbolic subset operations use the selected predicate domain, not a second ambient representation. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
