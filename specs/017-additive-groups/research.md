# Additive Groups implementation research

## Native computational implementation

Use native exact Sage additive inverses and addition on the actual selected parent, reusing [sage_symbolic.py](../../backends/sage_symbolic.py). [group implementation research](../013-groups/research.md) supplies the existing native GAP group-map basis for required underlying group actions. The additive-to-group structural functor and its object/map data are formal inputs; the adapter exposes the selected realization.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing Sage exact additive inverses.
