# Pointed sets

Category: `cat.pointed_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

The ordinary elements/pointed construction is basic and supplies stabilizers, not a specialized group research case. Sets@0/1 and the terminal-base instance of CosliceSets@0, using the actual generic elements constructor and finite universal maps. Core(Sets), automorphism groups and stabilizers are downstream consumers, not prerequisites of pointed products or quotients.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A point is (X,x:1→X) and a map f:(X,x)→(Y,y) satisfies fx=y. This is the elements category of id_Sets, equivalently 1/Sets, with actual comparison. Projection returns X and f, while the defining point x remains part of the selected object; the same carrier can bear several distinct marks. | Automorphisms.pointedSetsCategory, fun.pointed_sets.projection. |
| @0 | Zero object is the pointed singleton. Product has componentwise base point, retaining both pointed projections and their mediator; coproduct is disjoint union with marked points identified (wedge), retaining both injections and mediator. Kernels and cokernels of pointed maps are the fibre at the base point and the quotient collapsing the image to the base point, with actual pointed inclusion/projection and factors (equalizer/coequalizer of the map and the constant map at the target mark). | Actual finite set products, pullbacks and quotient descent; these are pointed constructions, not an assertion of additivity. |
| @0 | For an actual finite map preserve the selected point; construct the pointed map by the defining triangle and compare full maps. | PointedSets and CosliceSets; actual elements-category action. |

## Version 0

Finite nonempty selected labeled carriers with an actual mark 1→X; the empty carrier admits no such map. All point-preserving maps and the specified universal mediators. In [finite-structured-maps-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-structured-maps-v0.cas), exercise distinct marks on one carrier, both product/wedge factors, and the kernel/cokernel of (0,0,1) with actual nonidentity factors. Reject the identity between the distinct marked objects (it fails the defining triangle). General mathematics retains arbitrary base objects and maps.
