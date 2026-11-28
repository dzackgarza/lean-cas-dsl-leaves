# Boolean Algebras implementation research

## Native computational implementation

Use native Sage set algebra on the selected power object. `union`, `intersection`, `difference` and `symmetric_difference` are the tested operations in [Sets engine comparison](../001-sets/research.md#comparative-engine-selection); a complement uses the supplied ambient object. [sage_power_set.py](../../backends/sage_power_set.py) already calls Sage `Subsets`. The Boolean-algebra action and actual selected ambient data must be wired through the declared interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage set operations on the actual power object.
