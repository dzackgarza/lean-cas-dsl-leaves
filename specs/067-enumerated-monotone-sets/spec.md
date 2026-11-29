# Enumerated sets with monotone maps

Category: `cat.enumerated_monotone_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic chosen enumeration versus underlying ordered structure. Depends on EnumeratedSets, WellOrderedSets and actual maps.

**Concrete native-source demand.** [test_natural_numbers_and_finite_ordinals.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_natural_numbers_and_finite_ordinals.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Use the actual ranking and monotone map, not provider order.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For an enumerated set E use its selected ranking into natural positions and the induced order. A map E→F is the actual enumerated map satisfying monotonicity in those selected orders. | EnumeratedMonotoneSets, the wide subcategory of EnumeratedSets; Foundation/WellOrderedSetsRegistration. |
| @0 | The inclusion into EnumeratedSets acts identically on the underlying actual maps; the functor to WellOrderedSets carries the induced order and its monotone map. Evaluate rank, unrank and monotonicity on the specified finite domains. | fun.enumerated_monotone_sets.well_ordered_sets, enumeratedMonotoneInclusion; no such functor on arbitrary maps of EnumeratedSets. |

## Version 0

The selected finite rankings and named monotone map presentations already admitted at EnumeratedSets@0; preserve actual realized-position order.
