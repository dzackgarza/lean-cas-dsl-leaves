# Integral Lattice implementation research

## Native computational implementation

Reuse the existing Sage/GAP lattice and exact integer-matrix computations in [sage_discriminant.py](../../backends/sage_discriminant.py), [sage_modules.py](../../backends/sage_modules.py) and [gap_groups.py](../../backends/gap_groups.py). The current source contains specialized rank/cardinality and group-property handlers; it does not establish general lattice algorithms. Preserve the supplied Gram/form, actual inclusions, dual and discriminant maps. Consult the [Sage quadratic forms reference](https://doc.sagemath.org/html/en/reference/quadratic_forms/) and [Sagebrush](https://sagebrush.space/) ([engine source](https://github.com/sagemathinc/sagebrush)) / [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) where actual exact transforms and selected map data are supported.

Existing manifest: 4 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py), [`backends/sage_modules.py`](../../backends/sage_modules.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Existing Sage/GAP lattice algorithms.
