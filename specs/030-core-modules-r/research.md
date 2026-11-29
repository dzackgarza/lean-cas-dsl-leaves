# Core Modules R implementation research

## Native computational implementation

Reuse `rank()` and the exact module/linear-map implementation in [sage_modules.py](../../backends/sage_modules.py) and [module implementation research](../025-modules-r/research.md). Expose the declared rank functor and actual isomorphism actions on their admitted domains, including the fixed coefficient ring. The existing rank implementation is reusable; it does not by itself deliver the entire core-category map interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

### Annihilator

The registered annihilator functor targets Ideals at the actual coefficient ring. For an integer residue module, use its native quotient presentation and scalar-action kernel; the resulting principal ideal uses Sage's integer-ring ideal constructor. See [Ideals research](../047-ideals-r/research.md). Do not infer an annihilator from cardinality.

## Version-specific implementation choices

### Version 0

Existing exact rank and isomorphism routines.

### Version 1

Use native exact integer module and polynomial data, Sage rank/annihilator routines (rank returns the actual cardinal, with a finite integer encoding only via the finite-cardinal comparison) as applicable, and selected defining quotient maps. The ideal of the scalar quotient is represented by the actual ring ideal, not its index.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

For finite-dimensional vector spaces a basis identifies each with the free module on its basis index, so equal rank yields a chosen comparison once bases are selected. Over ℤ/n every element is killed by n and the class of 1 detects the annihilator; finite torsion has rationalization zero. Over a PID the invariant-factor theorem classifies finitely generated modules using the actual diagonal presentation; equality of rank alone cannot decide their isomorphism. Conjugation transports the full End ring since e is linear and invertible. See FOUNDATIONS §§13,46,74–75.
