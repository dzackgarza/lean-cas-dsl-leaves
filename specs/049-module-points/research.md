# Module points: native implementation research

Reuse native Sage module element and map interfaces, with actual coefficient and module parents. Carry the selected point and projection rather than reconstruct the module from the point. Formal placement needs no separate computational registration.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Retain the actual native point in the selected polynomial/integral/formed module and its projection and scalar parent; reuse Modules@1 instead of defining new point arithmetic.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Evaluation at 1 is inverse to m↦(r↦rm), since R-linear maps satisfy f(r)=rf(1). This is natural in M, proving the generalized-element comparison. The elements-category condition is exactly the commutation of that map; pointwise addition remains an operation in a fixed module, not a monoidal operation on arbitrary pointed modules.
