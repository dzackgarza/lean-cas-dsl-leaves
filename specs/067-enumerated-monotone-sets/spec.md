# Enumerated sets with monotone maps

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.enumerated_monotone_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic chosen enumeration versus underlying ordered structure. Depends on the finite domain of EnumeratedSets@0, WellOrderedSets@0 and actual finite set/core maps. No later selected-product or transported-ranking constructor is a prerequisite.

**Concrete native-source demand.** [test_natural_numbers_and_finite_ordinals.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_natural_numbers_and_finite_ordinals.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Use the actual ranking and monotone map, not provider order.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For an enumerated set E use its selected ranking into natural positions and the induced order. A map E→F is the actual all-function enumerated arrow satisfying monotonicity in those selected orders. For the finite ranking domain the order is x≤y iff r(x)≤r(y), using the actual comparison with the canonical natural encoding of Fin(n). | EnumeratedMonotoneSets, the wide subcategory of EnumeratedSets; Foundation/WellOrderedSetsRegistration. |
| @0 | The inclusion into EnumeratedSets acts identically on the underlying actual maps; the functor to WellOrderedSets carries the induced order and its monotone map. Evaluate rank, unrank and monotonicity on the specified finite domains. | fun.enumerated_monotone_sets.well_ordered_sets, enumeratedMonotoneInclusion; the two routes to Sets agree by enumeratedMonotoneToSetsComparison in Foundation/EnumeratedMonotone.lean. The inclusion is wide, not full; no such induced-order functor retaining the underlying functions exists on arbitrary maps of EnumeratedSets. |

## Version 0

The selected finite rankings and monotone maps between their selected carriers, including distinct rankings of one carrier and noninjective maps. Retain the named monotone map presentations already admitted at EnumeratedSets@0; this does not require a decision procedure on arbitrary infinite maps. Execute the ordered_rankings continuation of the linked independent acceptance: the reverse relabeling is invertible between opposite rankings, its composite with the collapsing map has the asserted graph along both forgetful paths, and the same reversal on a single increasing ranking is invalid here but is an actual EnumeratedSets arrow.
