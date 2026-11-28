# Additive Magmas implementation research

## Native computational implementation

Use native Sage exact parent addition (integer/residue and other admitted additive objects) from the arithmetic engine used in [ring implementation research](../020-rings/research.md). [sage_symbolic.py](../../backends/sage_symbolic.py) is the existing computational source. The declared additive carrier and operation are independently selected; wire that operation rather than interpreting it as multiplicative group law.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Exact integer/residue addition.
