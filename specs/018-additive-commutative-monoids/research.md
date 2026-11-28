# Additive Commutative Monoids implementation research

## Native computational implementation

Reuse the actual additive parent operation and zero from [AdditiveMonoids](../016-additive-monoids/research.md). Native sum routines of the existing engine are suitable for declared finite sums when their selected domain and zero agree. Wire the declared commutative structure and functor action; no new arithmetic engine is needed.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse addition and zero.
