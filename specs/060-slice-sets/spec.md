# Slices of Sets

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.slice_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic parameterized objects, relative products, fibres and base change. Sets@0/1, Arrows(Sets), Core(Sets), the actual generic constructor and finite universal maps.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For fixed B, an object is p:X→B; a map to q:Y→B is f:X→Y satisfying q f=p. Source, base and structure arrow are retained. The domain projection acts on f by f. Identity and composition are actual triangles. | ctor.slice, cat.slice_sets, fun.slice_sets.forget; Catalogue/Constructors and ConstructorRegistration. |
| @0 | For h:A→B, pullback h*:Sets/B→Sets/A sends p to A×_B X→A with actual square. Postcomposition h_!:Sets/A→Sets/B sends q to h q; h_!⊣h* by the universal pullback. Supply both actions, unit/counit and transposes. | Existing Over category and selected Sets pullback/mediator; ordinary adjunction to be registered. |
| @0 | The terminal object is id_B, initial ∅→B, product is pullback over B; compute finite limits as limits of the diagram augmented by the fixed base B and structure arrows, and finite colimits by the underlying colimit with its induced map to B (empty limit is id_B). For b:1→B the fibre is pullback along b. | Slice universal properties. Nonempty connected/other limit shape handled by adjoining the structure-arrow diagram to B, not by an unqualified ordinary limit assertion. |

## Version 0

Finite selected labeled carriers, including the empty carrier wherever the construction admits it; actual maps and universal mediators. General mathematics retains arbitrary base objects and maps.
Distinct defining arrows on one carrier over the same base are distinct
selected objects. Retain their actual structure arrows and induced map
actions, including the selected unit/counit and both inverse transposes.
The finite coequalizer uses the actual ordinary carrier quotient with the
unique descended map to the selected base; its factor must be a commuting
triangle and coequalize the parallel arrows. The nullary product and
coproduct have carriers B and the empty set, respectively, and retain the
identity of B and the unique map from the empty set.
The independent [finite base-change acceptance](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-slice-base-change-v0.cas)
exercises the exact maps at this introduction version, together with
Sets@1's ordinary finite-diagram interface, not a later relative-geometry API.
