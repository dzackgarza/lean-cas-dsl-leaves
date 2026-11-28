# Cardinalities implementation research

## Native computational implementation

Use native exact Sage integer comparisons for finite cardinal data and the formally declared comparison operation on the admitted finite/countable cardinal domain. Reuse the [Cardinals research](../003-cardinals/research.md) and its cardinal-value conversion. The source cardinality-to-cardinalities functor determines the comparison's domain; the adapter supplies the actual selected comparison, not a comparison of serialized cardinal descriptions. Exact comparison ports and their result types still need the released interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Exact comparisons on the required cardinal domain.
