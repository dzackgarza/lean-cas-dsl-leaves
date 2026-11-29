# Enumerated sets category interface

Category: `cat.enumerated_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), n∈ℕ, selected RankingData X (Fin n) or RankingData X ℕ (actual rank/unrank with inverse laws), construct the declared object of EnumeratedSets with that encoding. Enumerated ℕ and the required named ℤ/ℚ rankings use the actual selected Denumerable equivalences. | obj.enumerated_sets.ranked_fin, obj.enumerated_sets.ranked_countable, obj.enumerated_sets.naturals; required named Denumerable ranking objects using actual equivalences. |
| @0 | For E∈Ob(EnumeratedSets), Pos(E)={n∈ℕ: the chosen decoder is realized at n} as the actual enumerated object. indexMap_E: E⟶_EnumeratedSets EnumeratedNaturals, rank/indexOf denote its action at a point; nthMap_E:Pos(E)⟶_EnumeratedSets E; le_E:EnumeratedSetCat.of(U(E)×U(E))⟶_EnumeratedSets EnumeratedSetCat.of(Prop), the comparison of the two selected indices. Here EnumeratedSetCat.of uses the actual declared construction of an enumerated object, including the chosen enumeration; the underlying set of the codomain is Ω. Results use the actual underlying point types. | obj.enumerated_sets.realized_positions; op.enumerated_sets.ranked.rank, op.enumerated_sets.ranked.index_of, op.enumerated_sets.ranked.nth, op.enumerated_sets.ranked.le. |
| @0 | The actual forgetful functors EnumeratedSets⥤Sets and EnumeratedSets⥤CountableSets on E and its maps. | clf.sets.enumerated and fun.sets.enumerated_to_countable. |
| @0 | For selected encoding enc:X↪ℕ and decoder inverse on Pos(X)=im enc, actual encode/decode and both inverse equations on Pos(X). Decide realization of positions in the admitted finite and named rankings; a failed decoder outside Pos(X) is not a point of X. A ranking r:X≅Fin(n) or X≅ℕ compares enc with its actual inclusion. Two encodings of X have comparison enc′∘decode:Pos(X)→Pos′(X) with inverse; order depends on the selected encoding. | Actual EnumeratedSetCat and RankingData, not a chosen arbitrary sort order. |
| @0 | For finite selected ranked X,Y, give selected rankings of product/coproduct and finite function/list-of-fixed-length presentations via explicit index comparisons (mixed radix for products and sums of prior cardinalities for tags). Return actual encode/decode maps with boundary cases of empty factors and empty family. A finite map f:X→Y acts on realized positions by enc_Y∘f∘decode_X; this is not monotone unless the selected order condition is satisfied. | Sets finite constructions and actual ranking choices. |
| @1 | For an admitted singleton extent E, with actual singleton evidence, the unique ranking E≅Fin(1) determines its EnumeratedSets object. For an admitted progression with its selected index equivalence, the ranked object uses that equivalence, not the default CAS ordering. | Required named singleton and progression ranking constructions using the existing ranked object declarations; actual singleton/position evidence. |
| @1 | Extend the same realized-position, index, nth and relation maps and forgetful actions to these chosen rankings. | Same declarations; no arbitrary indexing of an unordered set. |
| @1 | For selected integer/rational/natural progression or singleton extent, choose the actual admitted finite or countable ranking with inverse. For a countable product of two selected countably infinite domains use a selected pairing bijection ℕ×ℕ≅ℕ and its inverse, not arbitrary countable product. Recover a sequence by evaluation of the actual selected nth map and compare enumerations via the realized-position iso.  | Actual selected RankingData, Denumerable and position equivalences. |

## Version 0

Foundation/Rankings and CatalogueRegistration: ranked_fin, ranked_countable, naturals, realized_positions objects; ranked.rank, index_of, nth and le operations of cat.enumerated_sets. Require selected ranking data and realized positions. Register the named RankedIntegers() and RankedRationals() objects via RankingData X Nat whose ranking and inverse come from the Mathlib Denumerable equivalence. Use obj.enumerated_sets.ranked_fin/ranked_countable/naturals/realized_positions and op.enumerated_sets.ranked.rank/index_of/nth/le. The selected ranking, including its inverse, is a formal parameter and not an engine choice.

## Version 1

Extend the initial ranked finite and named countable domain to the selected progression and singleton extents. A singleton ranking is unique, with actual independent singleton evidence; use the actual realized positions and inverse ranking map. The primitive singleton choices of the rational polynomial workload use this interface.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
