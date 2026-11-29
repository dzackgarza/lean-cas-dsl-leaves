# Core of pointed sets

Category: `cat.core_pointed_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic stabilizer of a point and conjugation of actual isomorphisms. Depends on PointedSets, Core(Sets), Groups@0, Subobjects(Groups)@0.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | An isomorphism (X,x)→(Y,y) is a selected bijection e:X≅Y with e(x)=y and its actual inverse. Composition, inverse and the forgetful action retain both maps. | Automorphisms.corePointedSetsCategory and actual core functor. |
| @0 | The stabilizer functor sends (X,x) to {g∈Aut_Set(X):g(x)=x}↪Aut_Set(X) and e to conjugation by e with the ambient map. Return actual stabilizer inclusion and evaluation; compare a supplied point-preserving bijection to its underlying map. | fun.core_pointed_sets.stabilizer; actual Groups/Subobjects(Groups) and Core(Sets) action. |

## Version 0

Finite selected labeled carriers, including the empty carrier wherever the construction admits it; actual maps and universal mediators. General mathematics retains arbitrary base objects and maps.
