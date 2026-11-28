# Modules Total implementation research

## Native computational implementation

Reuse the Sage module and exact coefficient-map primitives in [module implementation research](../025-modules-r/research.md) and [sage_presentations.py](../../backends/sage_presentations.py). The computational interface needs the supplied base-ring morphism and actual restriction/reindexing and cartesian maps; preserve these instead of reconstructing them from an equal scalar ring. Existing parent/field transport code is a candidate, not an established implementation of the total module category. Determine the native map calls from the declared fibre/reindexing signatures.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Preserve actual selected base and reindexed maps.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
