# Monoids implementation research

## Native computational implementation

Use the engine's native multiplication, identity and powers on the actual selected parent. Existing [sage_symbolic.py](../../backends/sage_symbolic.py) has parent and element arithmetic, and [gap_groups.py](../../backends/gap_groups.py) constructs native GAP groups. Reuse these computational APIs across compatible category leaves, with distinct declared ports. [ring implementation research](../020-rings/research.md) covers the exact arithmetic backend candidates. Unit and inherited operation transport require the actual declared map data.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The free-monoid adjunction is word evaluation with empty value one; uniqueness follows because words are products of their letters. A two-sided inverse is unique: if xy=yx=1 and xz=zx=1 then y=y(xz)=(yx)z=z. A congruence respects the unit automatically in the quotient. See FOUNDATIONS §§8,12 and Addendum Free Objects §8.
