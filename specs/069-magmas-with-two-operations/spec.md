# Magmas with two operations

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.magmaswithtwooperations`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

**Independent mathematical continuation.** [`ordinary-structured-algebra-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordinary-structured-algebra-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic structure below semirings and rings; original parity operation-role regression. Depends on Magmas, AdditiveMagmas, Sets.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object (X,m,a) retains two binary operation morphisms X×X→X. A morphism preserves both operation squares. Identity/composition and projections to the two magma roles use the selected operations, not their spelling. | Algebra/Catalogue.magmasWithTwoOperations, actual two-operation category realization. |
| @0 | For supplied finite tables decide the distinct associative/commutative laws of either operation and the stated left/right distributivity predicates. Products, equalizers, generated subobjects and compatible-relation quotients preserve both operations, with all defining maps. | Ordinary operation classifier and role-specific refinements; use the finite magma/quotient interface twice on the same carrier. |

## Version 0

Selected small finite operation tables and the two actual operations obtained by composing the named elementary rings' public additive and multiplicative APIs; no assumption of associativity, unit, distributivity or commutativity unless admitted.
