# Ideals of a fixed ring: native implementation research

Reuse Sage native ideals, e.g. ZZ.ideal(generator), and native quotient relation/kernel data. Compute the annihilator through the selected scalar action and existing module/ideal routines. For an integer residue module it is the kernel ideal of the actual quotient map: multiplication by r kills every class iff it kills the class of 1. General module annihilators need admitted presentations.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use Sage ZZ.ideal(generator) for the normalized principal ideal over the actual selected integer ring. The shared image exercised ZZ.ideal(4)==ZZ.ideal(-4). For a residue-module annihilator use the actual kernel ideal of the selected quotient homomorphism, not a dimension or an unrelated module cardinality.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
