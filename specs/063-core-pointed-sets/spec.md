# Core of pointed sets

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.core_pointed_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic stabilizer of a point and conjugation of actual isomorphisms. Depends on PointedSets@0, Core(Sets)@1 (finite Aut), Groups@0, Arrows(Groups)@0 and Subobjects(Groups)@0. Co-develop these finite domains; no End or named countable carrier is needed.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | An isomorphism (X,x)→(Y,y) is a selected bijection e:X≅Y with e(x)=y and its actual inverse. Composition, inverse and the forgetful action retain both maps. | Automorphisms.corePointedSetsCategory and actual core functor. |
| @0 | The stabilizer functor sends (X,x) to {g∈Aut_Set(X):g(x)=x}↪Aut_Set(X) and e to conjugation by e with the ambient map. Return actual stabilizer inclusion and evaluation; the map of subobjects is the actual commuting square with conjugation on the stabilizer and ambient group. Retain the inverse actions and the natural isomorphism comparing the ambient group to Aut of the forgotten pointed object, in both directions. Compare a supplied point-preserving bijection to its underlying map. | fun.core_pointed_sets.stabilizer; cell.core_pointed_sets.stabilizer_ambient; actual Groups/Subobjects(Groups) and Core(Sets) action. |

## Version 0

Finite nonempty selected labeled carriers with their actual points; no pointed object exists on the empty set. Admit supplied inverse pointed arrows at their actual endpoints. Reject a subgroup-point lift when its ambient permutation moves the selected mark. General mathematics retains arbitrary base objects and maps.
