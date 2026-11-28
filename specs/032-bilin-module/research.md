# Bilin Module implementation research

## Native computational implementation

[sage_bilinear_lift.py](../../backends/sage_bilinear_lift.py) already uses Sage `FiniteSetMaps` and `cartesian_product` for supplied finite pairing/inclusion data and returns object, hom, forward and backward outputs. Reuse those native operations and the actual previous output data. [module implementation research](../025-modules-r/research.md) supplies the exact module/map basis. The finite adapter is not a general bilinear-module algorithm: expose the declared change-value, base-change, forgetful and lift operations on their actual domains; preserve source/value modules and all dependent maps. Where existing formed-module software supplies a computation, bind it directly.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing formed-module routines and actual dependent maps.
