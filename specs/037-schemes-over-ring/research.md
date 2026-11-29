# schemes over ring — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebras_schemes.cas schemes.affine_line and affine_space. Depends on Schemes@0, Algebras@0.

**Selected computation.** Use actual Spec of the coefficient hom and relative Over object; Lean formal placement suffices with the native coefficient data from the algebra. No distinct engine for the relative category.

## Version 1

**Required use and dependencies.** #9 families.sage and research_workflows.sage: actual fibre/sections/base change and compatibility of defining maps. Requires Algebras@1, Schemes@1, CommutativeRings@3 where localization is needed.

**Selected computation.** Reuse Sage Extensions [relative_spec.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/relative_spec.py), [relative_proj.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/relative_proj.py), [base_change.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/base_change.py), [families.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/families.py) on admitted actual presentations. Compute tensor pushout of coordinate algebras, not a point sample; return actual cartesian square and residue maps from supplied point. Later geometry includes Legendre/A2 Picard–Fuchs and monodromy with actual integral/local-system maps, not merely indicial roots. Those require the differential/connection and cohomological interfaces, e.g. existing [monodromy.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/monodromy.py) and [connections.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/connections.py) and exact missing demands #9/sage-extensions#129/#192; these are additional source-prescribed mathematics, not supplied by affine base change alone.

## Choice of native realization

Relative affine base change is the actual selected coefficient/presentation pushout and map; its mathematical Spec observation uses the same native affine realization. This does not determine the later nonaffine family or monodromy computations. The concrete alternative implementations, input domains, native results and selection are compared in [036-schemes research](../036-schemes/research.md#comparative-selection-affine-geometry-and-its-actual-maps); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
