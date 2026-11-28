# Subobjects Sets implementation research

## Native computational implementation

Use native Sage subsets and finite maps, and retain the selected ambient set and inclusion. [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) establishes the relevant concrete set operations and labeled map interface. For images and predicate-defined subsets, reuse SymPy's [set API](https://docs.sympy.org/latest/modules/sets.html) at the admitted symbolic domains. The subobject's equality and map actions require its actual ambient and inclusion; they are not bare set equality. The subobject-specific interface has not yet been exercised.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage subsets with actual ambient identity and inclusion.
