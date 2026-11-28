# Monoids implementation research

## Native computational implementation

Use the engine's native multiplication, identity and powers on the actual selected parent. Existing [sage_symbolic.py](../../backends/sage_symbolic.py) has parent and element arithmetic, and [gap_groups.py](../../backends/gap_groups.py) constructs native GAP groups. Reuse these computational APIs across compatible category leaves, with distinct declared ports. [ring implementation research](../020-rings/research.md) covers the exact arithmetic backend candidates. Unit and inherited operation transport require the actual declared map data.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing Sage/GAP multiplication and unit.
