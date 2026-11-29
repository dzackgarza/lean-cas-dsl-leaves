# modules total — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX06/RX10 and elementary scalar change: actual restriction and finite-free extension, both semilinear presentations, unit/counit and actual maps. Depends on Modules@0, Rings/CommutativeRings@0 and selected coefficient homs.

**Selected computation.** For q:Z→Z/n use the actual native Zmod(n) parent and q as the scalar action r·x=q(r)x; do not reinterpret as a free Z-module. The total object/map, cartesian arrow and reindexing comparisons are formal actions on the same native data. Preserve q and the selected module map; native coercion does not determine which scalar map was chosen. Reuse Sage Extensions [base_change.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/base_change.py) and the existing [fibered_modules.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/fibered_modules.py) where their interfaces supply these operations.

**Elementary scalar change.** For finite free modules use the existing base-change operation on the selected coefficient hom and basis images, preserving the unit and counit and the actual cartesian/cocartesian presentations. Use [Modules over rings via extension](../071-modules-over-rings-ext/spec.md) for the actual extension category. For non-flat coefficient changes, the ordinary tensor observation does not assert an exact functor.

## Version 1

**Required use and dependencies.** Ordinary finite presented integral base change, including ℤ→𝔽₂ and ℤ→ℚ, with actual relation maps and the two adjunction transposes. The specified later localization and derived base changes retain their own admitted coefficient/model comparisons.

**Selected computation.** Use the actual extension-of-scalars implementation in Sage Extensions, acting on chosen relation maps via the actual coefficient hom; over a finite presentation this is extension of both free terms followed by the cokernel. Unit is m↦1⊗m and counit on pure tensors is s⊗n↦sn; retain their actual map actions. For polynomial-coefficient presentations use the same selected presentation maps of Modules@2 on the admitted exact coefficient domain. Preserve the already existing Oscar localization realization where the actual base map uses it. If the source calls for derived extension, use the specified resolution and actual derived tensor, not just the ordinary quotient.

## Choice of native realization

Scalar extension and restriction consume the original selected relation map and actual coefficient map. The existing presentation operations and Oscar-backed localization maps preserve these; converting to a second generic module type would duplicate the base-change comparison. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
