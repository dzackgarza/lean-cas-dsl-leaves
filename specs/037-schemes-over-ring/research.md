# Schemes Over Ring implementation research

## Native computational implementation

Reuse the actual affine algebra/ring maps and scheme computations chosen in [Schemes](../036-schemes/research.md) and [Algebras](../035-algebras/research.md). The selected map to Spec of the base ring is essential data for the relative interface. Formal placement needs no fabricated leaf call; any declared computation uses existing algebraic-geometry software with the supplied relative maps. No existing relative-scheme provider is registered.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Preserve the selected base map.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
