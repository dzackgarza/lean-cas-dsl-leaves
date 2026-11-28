# Enumerated sets category interface

Category: `cat.enumerated_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | rankedFin(X,n,r:X≃Fin(n)) → EnumeratedSets; rankedCountable(X,r:X≃ℕ) → EnumeratedSets; enumeratedNaturals(); rankedIntegers(),rankedRationals() with the actual selected Mathlib rankings. | obj.enumerated_sets.ranked_fin, obj.enumerated_sets.ranked_countable, obj.enumerated_sets.naturals; required named Denumerable ranking objects using actual equivalences. |
| @0 | realizedPositions(X) → {k:ℕ // k realized by the chosen decoder}; rank(X,x),indexOf(X,x) → ℕ; nth(X,k:realizedPositions(X)) → X; le(X,x,y) → Prop via index comparison. | obj.enumerated_sets.realized_positions; op.enumerated_sets.ranked.rank, op.enumerated_sets.ranked.index_of, op.enumerated_sets.ranked.nth, op.enumerated_sets.ranked.le. |
| @0 | forget(X),forget(f) → actual set/map; toCountable(X),toCountable(f) → actual countable set/map. | clf.sets.enumerated and fun.sets.enumerated_to_countable. |
| @1 | rankedSingleton(S;its extent has exactly one point) → ranked object with Fin(1); selected progression ranking via the actual admitted index equivalence. | Required named singleton and progression ranking constructions using the existing ranked object declarations; actual singleton/position evidence. |
| @1 | Extend realizedPositions,rank,indexOf,nth,le and forget/countable actions to those selected singleton and progression presentations. | Same declarations; no arbitrary indexing of an unordered set. |

## Version 0

Foundation/Rankings and CatalogueRegistration: ranked_fin, ranked_countable, naturals, realized_positions objects; ranked.rank, index_of, nth and le operations of cat.enumerated_sets. Require selected ranking data and realized positions. Register the named RankedIntegers() and RankedRationals() objects via RankingData X Nat whose ranking and inverse come from the Mathlib Denumerable equivalence. Use obj.enumerated_sets.ranked_fin/ranked_countable/naturals/realized_positions and op.enumerated_sets.ranked.rank/index_of/nth/le. The selected ranking, including its inverse, is a formal parameter and not an engine choice.

## Version 1

Extend the initial ranked finite and named countable domain to the selected progression and singleton extents. A singleton ranking is unique, with actual independent singleton evidence; use the actual realized positions and inverse ranking map. The primitive singleton choices of the rational polynomial workload use this interface.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
