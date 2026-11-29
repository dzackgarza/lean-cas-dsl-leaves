# Partial Orders implementation research

## Native computational implementation

Evaluate Sage's finite-poset implementation (see [posets reference](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html)) with the actual supplied relation and labeled carrier; reuse the set and map codecs from [Sets engine comparison](../001-sets/research.md#comparative-engine-selection). Preserve the selected ordering and check the map actions. No poset-specific adapter is present in the existing manifest; native relation and morphism handling still require verification.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage finite posets with selected relation and ordering.

### Version 1

Use exact Sage integer/rational/algebraic order comparisons at the selected linear-order presentations, preserving the morphism and inclusion data. Do not re-sort a selected order.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

In a finite poset every strict inequality is a chain of covers by induction on the number of intermediate points. A linear extension exists by recursively selecting minimal points of the remaining finite poset. These need not be unique; preserve the chosen extension. Extremal bounds are unique by antisymmetry.
