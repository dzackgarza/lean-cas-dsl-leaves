# Partial Orders implementation research

## Native computational implementation

Evaluate Sage's finite-poset implementation (see [posets reference](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html)) with the actual supplied relation and labeled carrier; reuse the set and map codecs from [Sets engine comparison](../001-sets/research.md#comparative-engine-selection). Preserve the selected ordering and check the map actions. No poset-specific adapter is present in the existing manifest; native relation and morphism handling still require verification.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage finite posets with selected relation and ordering.
