# Additive Monoids implementation research

## Native computational implementation

Reuse the native addition and zero of the selected exact Sage parent. [sage_symbolic.py](../../backends/sage_symbolic.py) contains existing element and arithmetic calls. Reuse the [additive magma implementation](../014-additive-magmas/research.md) with the declared unit and actual forgetful/morphism actions. Use the parent zero, not an untyped host numeral.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The additive-role comparison transports the word adjunction and finite closure from Monoids@0. A noncommutative additive monoid has ordered folds but not unordered folds; the latter are supplied by AdditiveCommutativeMonoids.
