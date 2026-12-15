# coord — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** matrix, companion, rank, RX-LIFT row-map and lattice Gram computations; finite specialization of actual two-frame comparison.

**Selected computation.** Use native Sage matrix/MatrixSpace over selected R, actual rectangular shape and basis comparison. Matrices are indexed arrays/first-class presentations of abstract homs via the two-frame comparison, not identifications; independent source/target frame changes act by A↦B_N⁻¹AB_M. Composition, inversion and rank use actual abstract-map endpoints/rank. Matrix det/trace/charpoly are legitimate native square-matrix operations; intrinsic endomorphism determinant/trace/charpoly require finite locally free/constant-rank hypotheses with the corresponding determinant-line/evaluation comparison, and independent frames of an endomorphism need not give conjugation. Reuse IndexedCoord@0; FLINT/Symplex exact matrices are plausible numeric kernels but do not remove the need for chosen frames and endpoints.

## Choice of native realization

The finite coordinate specialization has the same two-frame comparison and exact matrix operations; the available alternative exact matrix kernels are compared at Modules. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
