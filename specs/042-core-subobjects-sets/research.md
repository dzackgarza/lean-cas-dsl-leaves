# Core of subobjects of sets: native implementation research

Reuse Sage finite sets, inclusions and selected bijections. Execute the declared computed actions; preserve ambient and inverse maps. Do not equate selected subobjects by cardinality.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Reuse actual native finite/subset maps and declared inverse comparisons on the supported named and symbolic domains; the selected ambient/inclusion survives every core action.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

With a fixed ambient bijection a, the comparison of subobject domains is forced by monicity of j and exists exactly when the images agree after transport. For finite sets, a bijection carrying one subset to another can be assembled from independent bijections of the subset and its complement, proving the finite choice criterion. FOUNDATIONS 2.5 and 4.1.
