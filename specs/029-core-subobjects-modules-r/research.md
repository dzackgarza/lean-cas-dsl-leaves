# core subobjects modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike W06/W07 and linear_algebra.cas: rank and cardinality of actual spans, not ambient; changes of generating families retain actual inclusion. Depends on Subobjects(Mod_R)@0, Core(Mod_R)@0, Core(Subobjects(Sets)).

**Selected computation.** Use native span/kernel object and its actual domain/inclusion, native dimension/rank via the finite-cardinal comparison. An iso over fixed ambient is determined by equality of images; obtain actual comparison of basis coordinates via native linear solve. A general iso includes its ambient component.

## Version 1

**Required use and dependencies.** lattice and polynomial constant subobjects, integral index/quotient comparisons in #7.

**Selected computation.** Use actual Sage integer submodule and its quotient, Smith normal form with maps, and the existing module-presentation engine; use index/cardinality of quotient, never an equality inferred from rank. Transport along the actual supplied module iso by restriction and image, with inverse.

## Choice of native realization

Core subobject comparisons consume the selected ambient inclusion and its actual coordinate comparison. A new coordinate or group representation loses that data unless it reproduces the already available comparison. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
