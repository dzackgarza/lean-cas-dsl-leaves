# Coslices of Sets

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.coslice_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic pointed objects and universal free/quotient maps with a specified source. Sets@0/1, Arrows(Sets), Core(Sets), the actual generic constructor and finite universal maps.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For fixed B, object i:B→X and morphism f:X→Y to j:B→Y satisfy f i=j. Retain actual source, target and marked map; the carrier projection is X. | ctor.coslice, cat.coslice_sets, Constructors.coslice and ConstructorRegistration. |
| @0 | For h:A→B, precomposition h*:B/Sets→A/Sets sends j to jh; its left adjoint sends i:A→X to B→B⊔_A X by pushout, with actual cocone, unit/counit and both transposes. | Ordinary Under pushout/precomposition adjunction. |
| @0 | Initial id_B and terminal B→1; coproduct in the coslice is pushout over B; finite colimits are colimits of diagrams augmented by the marked base, and limits of underlying diagrams with induced structure arrow from B. | Actual coslice limits/colimits; the coproduct is not ordinary disjoint union forgetting the markings. |

## Version 0

Finite selected labeled carriers, including the empty carrier wherever the construction admits it; actual maps and universal mediators. General mathematics retains arbitrary base objects and maps.
Distinct defining arrows on one carrier under the same base are distinct
selected objects. Retain their actual structure arrows and induced map
actions, including the selected unit/counit and both inverse transposes.
The finite equalizer uses the actual ordinary carrier inclusion with the
unique lift of the selected marking; its factor must be a commuting
triangle and equalize the parallel arrows. The nullary product and
coproduct have carriers a singleton and B, respectively, and retain the
unique map from B and the identity of B.
The independent [finite base-change acceptance](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-slice-base-change-v0.cas)
exercises the exact maps at this introduction version, together with
Sets@1's ordinary finite-diagram interface, not a later relative-geometry API.
