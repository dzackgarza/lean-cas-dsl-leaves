# Pointed sets — implementation research

## Version 0

**Required native computations.** Pointed sets are the selected coslice over 1, so use
[Coslices](../061-coslice-sets/research.md) and the actual finite map and universal
construction operations in [Sets finite maps, diagrams and quotient descent](../001-sets/research.md#foundational-finite-construction-calculus). A point-preserving map is an ordinary map with
the given marked-point triangle. The product point is the mediator of the two marked
points; the wedge is their pushout with the two injections and actual mediators.
For f:(X,x)→(Y,y), its pointed kernel is the pullback of f along y:1→Y with the point
induced by x. Its pointed cokernel is the pushout of f along X→1: the projection
Y→Y⊔_X 1 identifies the image of f with the marked point. These defining diagrams
supply the universal properties and all continuing maps; no additivity is assumed.

**Implementation decision.** Reuse selected Sage finite maps/products and the finite
diagram construction and quotient descent already chosen in Sets. The native alternatives
for those computations are compared there. No new pointed-set arithmetic backend
or stand-alone wedge/cokernel algorithm is needed. A nonempty labeled carrier alone
is not a pointed set: the selected point must survive every operation. An empty
carrier admits no point from 1.
