# Well-ordered sets

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.well_ordered_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Ordinary order classifiers and actual order/encoding comparisons. Depends on LinearOrders@0 and finite Sets; the named ℕ case co-develops the corresponding domain of LinearOrders@1 and Sets@2. The comparison uses the finite/named cardinal domain of Cardinalities@0 and the ordinal domain of Ordinals@0.

**Concrete native-source demand.** [test_natural_numbers_and_finite_ordinals.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_natural_numbers_and_finite_ordinals.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Finite selected order, order isomorphism to its ordinal and the actual named natural order.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A well-ordered set is a linear order with the actual well-order property; morphisms are monotone maps. Forget to linear orders and to Sets, retaining the chosen order and underlying map. | wellOrderedClassifierRealization, wellOrderedToLinearOrder, wellOrderedToSets in Foundation/WellOrderedSetsRegistration.lean. |
| @0 | For a finite selected well-order use its actual unique order isomorphism to Fin(n) with increasing order; the two maps preserve all inequalities. For ℕ use its actual named order, not an enumeration chosen by a provider. | Order equivalence and actual finite-cardinal comparison; core order-type functor. |

## Version 0

Finite linearly ordered labeled extents and the actual named well-order on ℕ; compare selected order and underlying maps.
