# Semigroups implementation research

## Native computational implementation

Reuse the same native multiplication and morphism routines selected for [Magmas](../010-magmas/research.md), exposing the accepted associative structure and its actual forgetful action. For existing monoid/group/ring parents, use their selected underlying operation rather than an additional semigroup arithmetic layer. The category-wide action remains to be exercised.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Associativity makes evaluation independent of parenthesization by induction on ordered words. The free semigroup is the nonempty-list algebra under concatenation. For the left/right/two-sided ideals use the explicit products with S¹; they are the least corresponding ideals containing x because such ideals must contain x and be closed under the indicated multiplications. Semigroup operations are the Ass-algebra specialization of FOUNDATIONS 8.5 and 12.1.
