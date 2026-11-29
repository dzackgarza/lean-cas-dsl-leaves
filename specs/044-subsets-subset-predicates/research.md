# Subset predicates of subobjects: native implementation research

Reuse native extensional Sage set equality for finite subsets of the admitted ambient, retaining inclusion data and comparison context. Symbolic equality uses the selected decidable domain or declared unknown result.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Use native finite extensional comparisons and exact symbolic predicates for the selected families; compare the actual admitted ambient and subset representations, not strings or arbitrary point samples.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

For P(A)=(A=S), exactly S lies in its truth extent, giving the singleton comparison. For an ambient bijection, direct image is a bijection of power objects and equality/inclusion are preserved and reflected by it; this proves predicate transport. Equality of subsets is equality of their membership predicates, not of their symbolic descriptions.
