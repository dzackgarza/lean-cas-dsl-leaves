# Arrows Groups implementation research

## Native computational implementation

[gap_groups.py](../../backends/gap_groups.py) already builds native homomorphisms and calls their `Kernel()`, returning the actual subgroup inventory and inclusion. [GAP reference manual](https://docs.gap-system.org/doc/ref/chap0.html) documents the native group operations. Reuse those computations for the registered object kernel. For the functor's action on a square, use the supplied actual homomorphism restricted to the selected kernels; retain the corresponding inclusion square. The two current registrations are the starting interface, not proof of complete functorial map support.

Existing manifest: 2 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Reuse the existing GAP group-homomorphism and kernel implementation in `backends/gap_groups.py`.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The map [g]↦f(g) is well-defined, injective by the kernel relation, and surjective onto im f; its inverse gives the comparison. A fibre containing x is x·ker f, by multiplying another solution by x⁻¹. A hom out of H coequalizes f and g precisely when it kills all f(x)g(x)⁻¹ and hence their normal closure, proving the coequalizer. See [GAP Group Homomorphisms](https://docs.gap-system.org/doc/ref/chap40.html) and the kernel/image framework in FOUNDATIONS 54.1.
