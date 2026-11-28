# Linear Orders implementation research

## Native computational implementation

Use Sage's existing finite ordered parents/posets, with the actual supplied order, rather than sorting by an implementation-dependent key. Reuse the [partial-order interface research](../008-partial-orders/research.md) and the native finite-map handling. Verify both ordinary and reverse selected presentations and their maps; the current manifest does not establish a linear-order implementation.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage finite ordered domains with their actual selected order.
