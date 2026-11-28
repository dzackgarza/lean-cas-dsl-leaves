# Core Groups implementation research

## Native computational implementation

Use native GAP isomorphisms and automorphism computations, as supported by [GAP reference manual](https://docs.gap-system.org/doc/ref/chap0.html); reuse the actual homomorphism construction and point codecs of [gap_groups.py](../../backends/gap_groups.py). [group implementation research](../013-groups/research.md) describes that shared group-engine basis. Automorphism object, conjugation and map action must retain the actual selected isomorphisms and inverses. The existing manifest does not expose a complete Core(Groups) interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing GAP automorphism algorithms and exact residue maps.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
