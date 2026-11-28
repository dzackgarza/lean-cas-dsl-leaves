# Arrows Modules R implementation research

## Native computational implementation

Reuse the exact module and matrix operations in [module implementation research](../025-modules-r/research.md); use the selected arrow endpoints and native matrix/kernel computations. Sage matrix/module routines supply the algebraic primitives, but the existing [sage_modules.py](../../backends/sage_modules.py) registrations are primarily rank/cardinality, not a complete arrow-category kernel interface. Verify both the actual kernel object and its defining map, and the induced action on a square.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Exact matrix maps/commutative squares.
