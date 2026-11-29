# Point predicates of subobjects: native implementation research

Use native Sage finite-set membership on the actual selected extent. Associate the predicate with the ambient and inclusion, not an ad hoc Boolean kernel operation. Later symbolic domains use native decision routines and declared unknown behavior.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Use Sage exact finite/native carrier membership and SymPy contains on the specifically admitted symbolic representations; evaluate only actual decidable predicates, retaining unknown as distinct from false.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

A predicate's extent is its pullback of truth:*→Ω. Logical meet/join/negation give exactly intersection/union/complement by the membership equations. Pulling back p along f gives p∘f, with its actual classified pullback. These operations occur in the actual predicate-set object over the selected ambient; see FOUNDATIONS §§5–7 and Foundation/Subsets.
