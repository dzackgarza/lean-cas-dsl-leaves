# coord indexed — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX-LIFT exact nonidentity coordinates, spike W09 whole linear maps, #7 matrix presentation and changes of frame. Requires Modules@0 and IndexedBasedModule.

**Selected computation.** Use native matrix of f in the two selected frames; evaluate e_N⁻¹ f e_M, and reconstruct actual map by e_N A e_M⁻¹. Compose native matrices only with matching intermediate frame; otherwise insert actual frame-change map. Reuse Sage Extensions [morphism_matrices.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/module_morphisms/morphism_matrices.py) and native linear-map routines. No inference of abstract morphism equality from matrices with unrelated bases.

## Choice of native realization

The coordinate realization uses the actual abstract linear map and two selected frames; converting to another matrix library requires preserving those comparisons and the scalar parent. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
