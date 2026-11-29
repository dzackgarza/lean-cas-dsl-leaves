# Countable sets: native implementation research

Reuse Sage named parents and their finiteness/cardinality interfaces, plus independently declared countability evidence. No general enumeration algorithm is implied. Keep formal evidence and computational cardinal results distinct.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Countable closure under finite products and coproducts follows by composing the chosen injections into ℕ with pairing/tagging of naturals. A countable coproduct with supplied countable fibre encodings injects into ℕ². A quotient of a countable set has an injection into ℕ by choosing the least encoded representative in each equivalence class (mathematical existence, not an effective search without decidability). Countable unions of finite powers of a countable set are countable, giving finite-sequence and polynomial cases. A countably infinite product of binary choices is uncountable by Cantor. See FOUNDATIONS 48.1–48.2.
