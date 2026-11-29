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

### Version 2

Reuse native exact integer lattice, Gram/Smith, subgroup and quadratic-form operations. Sage and GAP supply the native integer-module and finite group machinery; compare Oscar/Hecke on the specified lattice construction and isometry-map domains before selecting an additional implementation. The gluing outputs must include actual embeddings, quotient and discriminant comparison, not just a Gram matrix.

## Mathematical basis of the API

The intrinsic lattice and chosen basis are distinct in FOUNDATIONS §§19–21. In coordinates the adjoint is the Gram matrix; under an actual basis change its pairing transforms by congruence, proving the coordinate comparison. Over ℤ, perfection over ℚ identifies the metric dual with the integral dual by x↦b(x,-), and the quotient comparison identifies its cokernel with the adjoint defect. The Smith form gives index abs det G for a nonsingular integral matrix. The induced pairings descend since adding a lattice vector changes the bilinear value by an integer and, on an even lattice, the square by an even integer. See [Nikulin, Integral symmetric bilinear forms (1980), §§1–3](https://www.mathnet.ru/eng/im1677) and FOUNDATIONS §§24–28. Signature and definiteness are real-form invariants, not data determined by discriminant cardinal alone.

For the Version 2 gluing comparison, integrality and evenness of the pullback lattice follow from isotropy of H and the polarization identity. Its dual consists of the points of L# whose discriminant classes annihilate H, so quotienting by the pullback of H gives H^⊥/H. The graph of an anti-isometry is isotropic by cancellation of the two quadratic values. The definite isometry search is finite: images of basis vectors must lie in finite norm shells (a bounded ellipsoid contains finitely many lattice points); their pairings and the invertibility of the resulting integral map decide the fibre. These are mathematical comparisons, not claims of an implementation.
