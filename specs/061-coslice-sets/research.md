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
