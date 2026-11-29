# Rings implementation research

## Native computational implementation

Reuse native Sage `ZZ`, `QQ`, `Zmod`, polynomial and matrix parents. [sage_symbolic.py](../../backends/sage_symbolic.py) constructs exact elements and polynomial coefficient maps and calls existing derivative/factor/root computations; [gap_backend.py](../../backends/gap_backend.py) already supplies residue-domain computations. See [Sage reference manual](https://doc.sagemath.org/html/en/reference/). Existing Sage/Singular/FLINT exact polynomial and matrix interfaces are the initial implementation candidates; for additional native computations consider [Sagebrush](https://sagebrush.space/) ([engine source](https://github.com/sagemathinc/sagebrush)) and [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) on their actual supported domains. Bind power-series coefficient operations to the engine's lazy/exact series interface, retaining the selected variable and coefficients. This is a source-based engine assignment, not an execution-tested complete Rings interface.

Existing manifest: 2 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_backend.py`](../../backends/gap_backend.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Use Sage ZZ, QQ and Zmod(n), native element arithmetic and actual coefficient homomorphisms. Reuse the existing exact arithmetic adapter and selected parents.

### Version 1

Use Sage PolynomialRing and MatrixSpace/matrix over the selected coefficient parent; reuse Singular/FLINT-backed native arithmetic and native change_ring/hom maps.

### Version 2

Use Sage AA/QQbar exact algebraic point representations with the selected real/complex inclusions and actual coefficient map, and Sage polynomial parents for admitted algebraic coefficient and multivariate domains. Native AA/QQbar are representations of supported points, not the mathematical real/complex field objects.

### Version 3

Use Sage LazyPowerSeriesRing, native coefficient evaluation and finite truncation, and the actual declared quotient by the ideal (t^n), represented by its coefficient data below degree n. Use add_bigoh(n) only to compute the finite coefficients, not as a replacement for exact quotient semantics. Reuse the tested callable-coefficient API in Sets research.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Characteristic is the generator of an ideal of ℤ, by the unique coefficient map, so the ideal determines the normalization. For a matrix over a commutative ring the finite free determinant is the scalar on its top exterior power, independent of basis; see [Stacks Project, 0FJ9](https://stacks.math.columbia.edu/tag/0FJ9) and FOUNDATIONS §14. The polynomial universal property gives evaluation and coefficient/variable change; for series a₀+a₁t+… with unit a₀, the inverse has b₀=a₀⁻¹ and b_n=−a₀⁻¹Σ_{i=1}^n a_i b_{n−i}, proving uniqueness/existence coefficientwise. Intrinsic linear invariants do not become independent set-level operations merely because an engine receives matrices.
