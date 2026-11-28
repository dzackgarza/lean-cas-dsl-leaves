# Cardinals implementation research

## Native computational implementation

Sage/passagemath supply arbitrary-precision integer cardinalities through `cardinality()`; use the actual selected finite value. [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) includes exact cardinality of a power set with 100 atoms, without enumeration, and infinite/empty product checks. [sage_backend.py](../../backends/sage_backend.py) and [sage_set_limits.py](../../backends/sage_set_limits.py) already distinguish supported countable domains and translate the engine's infinity marker. [gap_backend.py](../../backends/gap_backend.py) uses existing GAP size computations. The contract must carry the declared cardinal, not treat every infinite carrier as countable. Keep exact finite integers and the declared infinite cardinal form.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage exact integer cardinalities encoded in the declared finite-cardinal representation; reuse exact comparison/equality, not machine-width truncation.

### Version 1

Exact finite/aleph-zero representation.
