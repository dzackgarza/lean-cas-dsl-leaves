# Commutative Monoids implementation research

## Native computational implementation

Reuse the selected exact multiplication and identity from [Monoids](../012-monoids/research.md). Preserve the actual commutative structure and forgetful action on supplied objects and maps. Existing arithmetic code can serve multiple category interfaces; the declared commutative-monoid port remains a distinct obligation.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The free commutative monoid is the multiset quotient of words. Divisibility is transitive by multiplication; antisymmetry holds on mutual-divisibility classes by definition. If M is cancellative and a=bc,b=ad then cd=1, proving association by units. Pair multiplication and inverse give the group completion with the universal map [a,b]↦f(a)f(b)⁻¹. It is not the subobject of existing units.
