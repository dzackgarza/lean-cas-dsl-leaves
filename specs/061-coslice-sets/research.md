# Coslices of Sets — implementation research

## Version 0

**Required native computations.** Use the actual maps and equality of triangles of
[Sets finite maps, diagrams and quotient descent](../001-sets/research.md#foundational-finite-construction-calculus). Precomposition with h:A→B is ordinary map composition. Its left adjoint
on i:A→X is the pushout B⊔_A X with the selected injection of B. A map from this
pushout is determined by the prescribed maps from B and X that agree on A. The
adjunction transposes are the pushout mediator and restriction along the X injection;
they are inverse by pushout uniqueness. Retain the actual injections and mediators.

Finite coslice colimits are ordinary colimits of the diagram augmented by the marked
base and structure arrows. Limits use the compatible maps from the base to obtain the
induced map into the ordinary limit. The empty colimit is id_B and the empty limit
is B→1. In particular the coslice coproduct is a pushout, not an unmarked disjoint union.

**Implementation decision.** Use the existing Sage finite maps and selected Sage Extensions
finite-diagram colimits/limits with their defining maps. The comparative native diagram
research in Sets covers CAP's alternative and the actual label conversions. The coslice
requires these existing computations rather than a new coslice-specific algorithm or
engine; formal coslice and adjunction declarations belong to lean-categories.

For u:(X,i)→(Y,j) under A the pushout map is the mediator with
restrictions the selected injection of B and u followed by the injection
of Y. Agreement on A follows from u i=j; uniqueness implies identity and
composition. The unit is the injection of X, not a freshly chosen map.
Use the actual [pushout_construction](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/abstract_categories/cat.py#L970-L982);
the shared selected colimit is sufficient, including the dependent maps.
The independent test uses a noninjective base map so its pushout
identifies two marked points. A coproduct of the carriers, or an
apex reconstructed from its size, cannot satisfy the unit equations.

The formal [Over/Under creation interfaces](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Over.html) prove that the forgetful functor from a coslice creates limits. The selected carrier equalizer and its mediator from the base supply the complete relative result: uniqueness of the lift proves its relative triangle. Reuse the existing native `equalizer_construction` and `factor` of Sets, not a separate relative subobject algorithm. An identity triangle on the source need not equalize the selected pair. The selected base B is an input to the empty colimit (identity of B); the empty limit has the unique map to the singleton.
