# Core of well-ordered sets

Category: `cat.core_well_ordered_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Order type is a core invariant, not an unrestricted order-preserving-map invariant. Depends on WellOrderedSets@0 and Ordinals@0; co-develop the actual finite comparison and its inverse with the finite order interface.

**Concrete native-source demand.** [test_ordinals_archive_reconciliation.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_ordinals_archive_reconciliation.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Order type distinguishes ordinary ordinal products even when cardinals agree.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A core morphism is the actual order isomorphism, with inverse monotone map; underlying bijection alone is insufficient. | Core(WellOrderedSets), coreWellOrderedSetsRealization. |
| @0 | OrderType:Core(WellOrderedSets)→Ordinals sends the selected well-order to its order type; for a finite chain this is its finite ordinal, for ℕ it is ω. Retain the actual order comparison on the selected realization and its inverse. On a core arrow f:X≅Y the action is the unique arrow OrderType(X)→OrderType(Y) supplied by the equality of order types; an arbitrary monotone map does not have this action. | fun.well_ordered_sets.order_type, orderTypeFunctor in Foundation/WellOrderedSetsRegistration.lean. |

## Version 0

Finite and the named natural well-order, with actual monotone bijection and inverse. Exercise the selected opposite rankings in ordered-cardinals-ordinals-v0.cas: their relabeling and inverse compose to the respective identities, and the actual core map has ordinal arrow 3→3.
