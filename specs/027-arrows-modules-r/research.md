# Arrows Modules R implementation research

## Native computational implementation

Reuse the exact module and matrix operations in [module implementation research](../025-modules-r/research.md); use the selected arrow endpoints and native matrix/kernel computations. Sage matrix/module routines supply the algebraic primitives, but the existing [sage_modules.py](../../backends/sage_modules.py) registrations are primarily rank/cardinality, not a complete arrow-category kernel interface. Verify both the actual kernel object and its defining map, and the induced action on a square.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

### Ordinary linear algebra first

Reuse native Sage matrix kernels and images over the selected rational parent, with basis matrices and inclusion maps. Cokernel/coimage computations use the selected quotient and actual projection; see [Quotients research](../048-quotients-modules-r/research.md). Develop this with ordinary module maps before dependent formed-module lifts. Verify orientation and equations of the actual maps, not just basis sizes.

## Version-specific implementation choices

### Version 0

Exact matrix maps/commutative squares.

### Version 1

Use actual Sage polynomial linear derivative and constants inclusion with native polynomial coefficient data; use native exact integral matrix kernel/image and normal-form transforms for the admitted finitely presented arrows. Preserve the orientation and actual source/target maps.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
