# Subobjects of bilinear modules: native implementation research

Reuse native exact module inclusion, kernel and form restriction routines with actual scalar/value modules and basis transformations. Existing sage_bilinear_lift supplies the starting leaf. Ranks or Gram entries alone do not identify selected subobjects.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Retain the selected native inclusion and actual pairing maps of successive restrictions; use the composed native module maps and the same declared formed-module interfaces, not a fresh subobject with coincident cardinality.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The restriction of a form along a module mono is determined by pullback of its pairing, so a containment over B induces a unique form-preserving map. This proves the meet/join descriptions on fixed-ambient subobjects. Image and inverse image use the module factorization and actual restricted pairings; preservation follows from the formed-map equation. Radical-freeness is not inherited by arbitrary restrictions, so lattice admission remains separate (FOUNDATIONS §§15,18–19).
