# Core Subobjects Modules R implementation research

## Native computational implementation

Reuse the [Subobjects(Modules) research](../028-subobjects-modules-r/research.md) and [module research](../025-modules-r/research.md). Native exact rank and isomorphism routines are the candidate computations. Retain actual isomorphisms of the selected subobjects and their comparison maps; rank is an invariant output, not an identification. Verify the complete invariant functor/action interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse exact module isomorphisms and rank.

### Version 1

Reuse exact Sage module invariants and the actual selected isomorphism maps of the integral and polynomial subobjects. Rank follows the declared scalar-ring semantics.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The core remembers the ambient square. A map over id_M is unique because the target mono is monic; isomorphism over id is exactly equality of the two images. Index is by definition cardinality of the quotient, not rank of the submodule. Over a PID full-rank integral submodules have torsion quotients; finite index over ℤ follows from finite generation and finite residue rings. See FOUNDATIONS §§73–75 and 28.1.
