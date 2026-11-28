# Enumerated sets category interface

Category: `cat.enumerated_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Version 0

Foundation/Rankings and CatalogueRegistration: ranked_fin, ranked_countable, naturals, realized_positions objects; ranked.rank, index_of, nth and le operations of cat.enumerated_sets. Require selected ranking data and realized positions. Register the named RankedIntegers() and RankedRationals() objects via RankingData X Nat whose ranking and inverse come from the Mathlib Denumerable equivalence. Use obj.enumerated_sets.ranked_fin/ranked_countable/naturals/realized_positions and op.enumerated_sets.ranked.rank/index_of/nth/le. The selected ranking, including its inverse, is a formal parameter and not an engine choice.

## Version 1

Extend the initial ranked finite and named countable domain to the selected progression and singleton extents. A singleton ranking is unique, with actual independent singleton evidence; use the actual realized positions and inverse ranking map. The primitive singleton choices of the rational polynomial workload use this interface.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
