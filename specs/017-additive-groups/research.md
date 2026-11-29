# Additive Groups implementation research

## Native computational implementation

Use native exact Sage additive inverses and addition on the actual selected parent, reusing [sage_symbolic.py](../../backends/sage_symbolic.py). [group implementation research](../013-groups/research.md) supplies the existing native GAP group-map basis for required underlying group actions. The additive-to-group structural functor and its object/map data are formal inputs; the adapter exposes the selected realization.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The unique ℤ-action on an abelian group is integer repeated addition/negation. Additive homomorphisms preserve it by induction on nonnegative integers and inversion, yielding the equivalence with ℤ-modules. This gives the correct owner of finitely generated abelian presentation invariants. See FOUNDATIONS 90.1 and 90.1.2.
