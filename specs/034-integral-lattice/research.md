# Integral Lattice implementation research

## Native computational implementation

Reuse the existing Sage/GAP lattice and exact integer-matrix computations in [sage_discriminant.py](../../backends/sage_discriminant.py), [sage_modules.py](../../backends/sage_modules.py) and [gap_groups.py](../../backends/gap_groups.py). The current source contains specialized rank/cardinality and group-property handlers; it does not establish general lattice algorithms. Preserve the supplied Gram/form, actual inclusions, dual and discriminant maps. Consult the [Sage quadratic forms reference](https://doc.sagemath.org/html/en/reference/quadratic_forms/) and [Sagebrush](https://sagebrush.space/) ([engine source](https://github.com/sagemathinc/sagebrush)) / [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) where actual exact transforms and selected map data are supported.

Existing manifest: 4 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py), [`backends/sage_modules.py`](../../backends/sage_modules.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Existing Sage/GAP lattice algorithms.

### Version 1

Use Sage integral-lattice and native integer matrix normal forms, returning the actual maps required by the selected discriminant/quotient. Oscar/Hecke is an additional existing lattice engine to assess on wider lattice domains, not a reason to replace the first exact Sage implementation.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
