# Finite Sets implementation research

## Native computational implementation

Reuse the concrete Sage `Set`, `FiniteSetMaps` and product/limit implementations from [Sets engine comparison](../001-sets/research.md#comparative-engine-selection). [sage_backend.py](../../backends/sage_backend.py) already contains the named finite parent and cardinality/finiteness handlers. Keep the selected finite witness and forgetful action with the result. An unordered extent and an explicitly chosen enumeration are different data; use Sage's enumerated parent only where the selected presentation requires it. Verify the registered finite-category constructions with their actual witnesses.

Existing manifest: 2 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/sage_backend.py`](../../backends/sage_backend.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Reuse Sage finite sets/maps and their actual declared witnesses.
