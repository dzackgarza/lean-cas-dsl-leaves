# Magmas implementation research

## Native computational implementation

Reuse the native Sage and GAP multiplication on the supplied parent. [sage_symbolic.py](../../backends/sage_symbolic.py) contains the existing exact-arithmetic adapter and [gap_groups.py](../../backends/gap_groups.py) the native group/parent conversions. Take only their actual engine computations; the published binary-operation classifier and selected structure determine which operation is being called. [ring implementation research](../020-rings/research.md) describes the shared ring-engine basis; a category-wide magma interface still needs its own registered ports.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse existing Sage/GAP integer and residue multiplication.
