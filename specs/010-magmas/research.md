# Magmas implementation research

## Native computational implementation

Reuse the native Sage and GAP multiplication on the supplied parent. [sage_symbolic.py](../../backends/sage_symbolic.py) contains the existing exact-arithmetic adapter and [gap_groups.py](../../backends/gap_groups.py) the native group/parent conversions. Take only their actual engine computations; the published binary-operation classifier and selected structure determine which operation is being called. [ring implementation research](../020-rings/research.md) describes the shared ring-engine basis; a category-wide magma interface still needs its own registered ports.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The free magma evaluation is recursive on its tree; the extension of a function on leaves is unique by that recursion. The closure construction is the least operation-closed subset by intersection. A congruence gives a well-defined quotient operation precisely by its compatibility condition. These constructions and the hom set are the ordinary realizations of FOUNDATIONS §§8–12; higher coherences follow the selected operadic classifier, not a reassociation rule on trees.
