# Enumerated sets with monotone maps

Category: `cat.enumerated_monotone_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic chosen enumeration versus underlying ordered structure. Depends on EnumeratedSets, WellOrderedSets and actual maps.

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
