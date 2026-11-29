# Arrows of sets: native implementation research

Reuse Sage FiniteSetMaps and retained finite graphs. Construct squares from their actual component maps; use native composition. Formal-only constructions require no extra computational registration.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

A square is precisely a natural transformation between the two [1]-diagrams; composition and inversion are componentwise. The kernel pair identifies x and x′ exactly when f(x)=f(x′), so the induced map from its quotient to im f is a bijection with actual factorization maps. This is a classical exactness comparison of Sets, not a claim about arbitrary higher images. FOUNDATIONS §§4.1,41–46.
