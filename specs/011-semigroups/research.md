# Semigroups implementation research

## Native computational implementation

Reuse the same native multiplication and morphism routines selected for [Magmas](../010-magmas/research.md), exposing the accepted associative structure and its actual forgetful action. For existing monoid/group/ring parents, use their selected underlying operation rather than an additional semigroup arithmetic layer. The category-wide action remains to be exercised.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Same selected associative operation.
