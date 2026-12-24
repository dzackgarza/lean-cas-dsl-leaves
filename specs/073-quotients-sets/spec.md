# Quotients of Sets

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Quotients(Sets)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Sage Quotients/Subquotients and the existing Sets quotient and image computations supply a basic category independent of any research consumer. Depends on Sets@1 and Arrows(Sets)@0, and Subobjects(Sets)@0 for the supplied finite mono arrows and their squares, not the named-ambient image transport of Subobjects(Sets)@1. The full epi-arrow subcategory uses the same actual mapping objects and square composition; no new primitive computation is needed solely to change the category of an admitted epi arrow.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object q:X↠Q is an epi arrow in Sets; a morphism to r:Y↠P is a commuting square (f,g) with r f=g q. At fixed X the relation is refinement of kernel pairs. | Use the actual full epi-arrow subcategory of Arr(Sets); register the generic quotient constructor, not a host quotient token. |
| @0 | Given equivalence relation E on X, form q:X→X/E, retain E≅X×_Q X and the two projections. For a compatible f:X→Y the unique descent Q→Y sends [x] to f(x). A selected class lift is a point of q⁻¹(y), not a canonical inverse. When the input is a generating pair rather than an equivalence relation, its coequalizer generates the equivalence closure; the effective relation is the actual kernel pair of that projection. | Sets@1 effective equivalence relations and coequalizer, actual quotient comparison. |
| @0 | For f:X→Y compute the induced map on selected quotients only on the relation-preserving domain, with the defining square. Reject a proposed descent that is not constant on each source class, even if the target has the right cardinality. For the image factorization use the kernel-pair quotient and actual comparison to im(f). | Actual quotient descent and image functor; no conflation of relation and chosen representative. |
| @0 | A selected subquotient presentation of X is the span X←S→Q with mono i:S↪X and epi q:S↠Q (a common source, not a composable chain). A morphism of presentations to Y←T→P consists of a:X→Y, b:S→T, c:Q→P with a i=j b and c q=r b. Given a and an admitted b, c exists exactly when r b is constant on the q-fibres and is unique by surjectivity. Compare actual diagrams rather than equating quotient carriers or selecting new representatives. | Use the actual generic walking-span diagram and its natural transformation; establish their registration at lean-categories if absent. Sage Subquotients evidence. Do not infer an arbitrary map between such presentations from an isomorphism of Q. |

## Version 0

Finite labeled sets and supplied finite equivalence relations, actual projection and maps; no arbitrary infinite quotient equality decision.

The independent [finite quotient control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-quotient-actions-v0.cas) checks a transitive closure with an isolated point, the actual kernel-pair comparison in both directions, two distinct induced squares on the same quotient arrows, the actual coimage/image comparison and both squares of a selected subquotient span. Reject a nonconstant factor through the selected quotient, a factor through a mono omitting an image point, and a span map whose inclusion square fails. The full API above remains required.
