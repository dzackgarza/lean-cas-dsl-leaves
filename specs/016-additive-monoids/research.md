# Additive Monoids implementation research

## Native computational implementation

Reuse the native addition and zero of the selected exact Sage parent. [sage_symbolic.py](../../backends/sage_symbolic.py) contains existing element and arithmetic calls. Reuse the [additive magma implementation](../014-additive-magmas/research.md) with the declared unit and actual forgetful/morphism actions. Use the parent zero, not an untyped host numeral.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing Sage exact addition and zero.
