# Arrows Bilin Module implementation research

## Native computational implementation

Reuse native map application and construction from [BilinModule](../032-bilin-module/research.md). The current [sage_bilinear_lift.py](../../backends/sage_bilinear_lift.py) exports the four lift outputs; they are registered at the existing input forms associated with this arrow category. Retain the actual object and map outputs, source/target and induced square. The complete declared arrow actions remain to be verified.

Existing manifest: 4 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/sage_bilinear_lift.py`](../../backends/sage_bilinear_lift.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Reuse actual formed-module maps, not just ambient matrix data.

### Version 1

Use native module-map composition and exact pairing compatibility for the selected formed morphisms; keep the maps supplied by the actual lifts rather than recalculate a matching example from its shape.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

If f preserves b then every vector in ker f pairs to zero in both positions, proving the stated descent and the image/coimage comparison by the module isomorphism theorem. This does not make every form category additive or give it arbitrary categorical kernels/cokernels. The mono-lift and factorization are the selected universal diagrams in FOUNDATIONS §§31 and 57; preserve their domains.
