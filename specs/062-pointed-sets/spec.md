# Pointed sets

Category: `cat.pointed_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

The ordinary elements/pointed construction is basic and supplies stabilizers, not a specialized group research case. Sets@0/1, Arrows(Sets), Core(Sets), the actual generic constructor and finite universal maps.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A point is (X,x:1→X) and a map f:(X,x)→(Y,y) satisfies fx=y. This is the elements category of id_Sets, equivalently 1/Sets, with actual comparison. Projection returns X and f. | Automorphisms.pointedSetsCategory, fun.pointed_sets.projection. |
| @0 | Zero object is the pointed singleton. Product has componentwise base point; coproduct is disjoint union with marked points identified (wedge), retaining both injections and mediator. Kernels and cokernels of pointed maps are the fibre at the base point and the quotient collapsing the image to the base point. | Actual finite set products, pullbacks and quotient descent; these are pointed constructions, not an assertion of additivity. |
| @0 | For an actual finite map preserve the selected point; construct the pointed map by the defining triangle and compare full maps. | PointedSets and CosliceSets; actual elements-category action. |

## Version 0

Finite selected labeled carriers, including the empty carrier wherever the construction admits it; actual maps and universal mediators. General mathematics retains arbitrary base objects and maps.
