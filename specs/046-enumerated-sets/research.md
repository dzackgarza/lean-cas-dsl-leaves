# Enumerated sets: native implementation research

Reuse Sage finite enumerated parents and native rank/unrank or the selected ranking maps. On named infinite domains implement the actual admitted index equivalence using the native routine or exact arithmetic. The spike changed conventions; verify the chosen forward/inverse maps independently, not library-default order.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use FiniteSetMaps and the actual supplied ranking and inverse. For the named integer and rational ranking maps, use the declared Mathlib Denumerable equivalence (or the same verified existing ranking computation through a provider); never substitute native CAS iteration order. On the installed Mathlib, indices 0..4 gave 0,-1,1,-2,2 for integers and 0,-1,-1/2,1,1/2 for rationals.

### Version 1

Use the supplied realized-position and inverse maps on the selected progression and singleton; native finite maps retain the actual selected singleton point. A singleton proof is not inferred from an untrusted native cardinality.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The two rank/unrank equations give the unique inverse on realized positions; comparing two encodings uses their actual inverses. The mixed-radix map for finite sets is a bijection by quotient/remainder (zero-size cases have empty product carrier when a factor is empty). The chosen countable pairing of two naturals gives the analogous countable comparison. Mathlib Denumerable/Encodable and Foundation/Rankings implement these presentations; no encoding-order preservation follows for an arbitrary map.
