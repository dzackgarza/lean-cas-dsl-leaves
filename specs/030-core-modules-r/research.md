# Core Modules R implementation research

## Native computational implementation

Reuse `rank()` and the exact module/linear-map implementation in [sage_modules.py](../../backends/sage_modules.py) and [module implementation research](../025-modules-r/research.md). Expose the declared rank functor and actual isomorphism actions on their admitted domains, including the fixed coefficient ring. The existing rank implementation is reusable; it does not by itself deliver the entire core-category map interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing exact rank and isomorphism routines.

### Annihilator

The registered annihilator functor targets Ideals at the actual coefficient ring. For an integer residue module, use its native quotient presentation and scalar-action kernel; the resulting principal ideal uses Sage's integer-ring ideal constructor. See [Ideals research](../047-ideals-r/research.md). Do not infer an annihilator from cardinality.
