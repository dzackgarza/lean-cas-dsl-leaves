# Pointed sets — implementation research

A point x:1→X and the object (X,x) are distinct; the native constructor consumes both X and its actual selected point. The generic point/element comparison is the evaluation at the unique singleton point and its inverse constant map. The selected terminal coslice/ordinary category of elements comparison retains both maps, and the projection forgets only the mark, not its separate public accessor.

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

The existing formal [Elements(id_Sets) realization](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean#L326-L331)
and its projection give the mathematical owner; the equivalence to the terminal
coslice sends (X,x) to x:1→X, with identical triangles on maps. Products,
wedges, kernels and cokernels use the selected generic diagrams and their
mediators, including the induced marked point. No Core or group backend is
needed until the downstream stabilizer calculation. A carrier-keyed point
cache or separate pointed quotient solver would discard or duplicate the
very structure the construction is meant to preserve.


For a finite pointed diagram with carrier diagram D, the marked singleton
gives a cone over D. The universal map from that singleton into the selected
set limit is the induced mark; every pointed cone factors uniquely by the
set limit, and the factor preserves the mark by uniqueness of the singleton
mediator. For colimits use the diagram with the common singleton adjoined
as a new initial vertex mapping by each actual mark. Pointed cocones with
target (Y,y) are precisely cocones of this augmented diagram whose singleton
component is y. The set colimit thus carries the actual singleton leg and
its unique descended factors preserve the mark. For a nonempty connected
shape the diagram arrows already identify the marks; for the empty diagram
the augmented diagram consists solely of the singleton, and for a disconnected
shape a bare set colimit need not identify its different component marks.
These are instances of Mathlib
[Limits.Elements](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Elements.html)
and [Limits.Over](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Over.html).
A pointed coequalizer of parallel nonzero maps must not be implemented as
a cokernel: it identifies the paired values of the two maps, not their
images with the mark. Retain the actual quotient projection, with its
composite with the selected target mark. The pointed pushout and pullback
retain the same selected carrier legs and induced mark and mediators
described above.

A Sage 11.0.beta5 probe using the existing
[Sage Extensions equalizer/coequalizer](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/tests/sets/test_equalizers_and_coequalizers_of_finite_sets.sage)
and [pullback/pushout](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/tests/categories/test_selected_pullbacks_and_pushouts.sage)
APIs on f=(0,1,3), g=(1,2,3) verified both mark triangles, the two
coequalizer classes, descended map and inverse comparison, both pullback
projections of the actual mediator, and the five pushout classes and two
mediator restrictions. Use these selected constructions and the actual
diagram vertex maps (native indexing differs from the public cospan/span
order); do not infer a leg from its endpoint, which is the same on both
sides of this span. This is native capability evidence; the checked public
pointed construction and formal comparison remain to be delivered. No
different CAS solver is required: the existing finite set comparison
covers the needed computations, and the terminal coslice supplies the
only extra mark data. Do not enumerate unrelated maps or add a second
pointed construction interface.
