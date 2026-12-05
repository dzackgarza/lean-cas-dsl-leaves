# based module indexed — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike/linear-algebra actual coordinates, RX-LIFT nonidentity coordinate, ideal generator cover and #7 dual basis/coordinate examples. Requires Modules@0, IndexedFreeCover@0, actual chosen finite basis.

**Selected computation.** Use native Sage FreeModule/basis_matrix and actual coordinate_vector or solve through basis matrix, retaining forward and inverse map. Reuse the existing Sage Extensions [framed_free_modules.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/framed_free_modules.py) and native basis operations; the based morphism equation is formal, not arbitrary matrix hom. For later admitted coefficients use same declared finite basis comparison. A basis choice is not implied merely by a free cover.

## Choice of native realization

A chosen frame is an actual free-module comparison with both directions; use native basis/coordinate operations in the selected parent and retain those maps. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
