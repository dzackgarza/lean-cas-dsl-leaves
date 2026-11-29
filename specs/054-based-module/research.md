# based module — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Finite-rank specialization of IndexedBasedModule@0 for matrix and lattice basis consumers, including zero rank.

**Selected computation.** Use the same native chosen basis and actual coordinate comparison Fin(n); rank is cardinal of basis index, with explicit finite observation. Reuse IndexedBasedModule, no new engine or frame category implementation.

**Carrier comparison for #10.** The formal model is the selected invertible augmentation in [TruncatedResolutions.lean](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/TruncatedResolutions.lean), using `Finsupp.linearEquivFunOnFinite R R (Fin n)` as in [Based.lean](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Lattices/Valued/Based.lean). Compose the actual inverse augmentation with this finite-support comparison; the reverse composite uses their actual inverses. Reuse the selected coordinate maps in IndexedBasedModule and the module realization. Native coordinate extraction is not a new enumeration operation; rank/unrank belongs to EnumeratedSets and consumes the actual comparison. Ordinary coordinates of the standard free module suffice only when the selected augmentation is the standard one. A changed frame needs its own inverse. The computation for the empty frame uses the unique zero vector and the empty coordinate tuple, without requiring a ranked coefficient set.

## Choice of native realization

The finite index specialization consumes the same selected frame, not a separately chosen basis of equal rank. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
