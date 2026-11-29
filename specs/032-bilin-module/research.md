# Bilin Module implementation research

## Native computational implementation

[sage_bilinear_lift.py](../../backends/sage_bilinear_lift.py) already uses Sage `FiniteSetMaps` and `cartesian_product` for supplied finite pairing/inclusion data and returns object, hom, forward and backward outputs. Reuse those native operations and the actual previous output data. [module implementation research](../025-modules-r/research.md) supplies the exact module/map basis. The finite adapter is not a general bilinear-module algorithm: expose the declared change-value, base-change, forgetful and lift operations on their actual domains; preserve source/value modules and all dependent maps. Where existing formed-module software supplies a computation, bind it directly.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing formed-module routines and actual dependent maps.

### Version 1

Use native exact Sage module maps and matrix pairing operations, compose the actual previously returned maps, and preserve all selected scalar/value parameters. The existing [bilinear lift adapter](../../backends/sage_bilinear_lift.py) is a reuse candidate only at its verified interface; use actual declared outputs for every prescribed stage.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Pullback of a bilinear map is linear in that form, and composition of pullbacks is contravariant; this is exactly FOUNDATIONS 15.2. A quotient pairing is well-defined iff replacing either argument by an element of the relation submodule leaves its value unchanged, hence both radical conditions. Orthogonal complement is the specified adjoint kernel. Orthogonal sum has mutually orthogonal injections, but an arbitrary pair of maps out of the summands need not have orthogonal images, so the sum is not in general a categorical coproduct (FOUNDATIONS 22.2). The quadratic and bilinear conventions are those of §§16–17.
