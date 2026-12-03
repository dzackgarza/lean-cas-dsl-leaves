# Enumerated sets category interface

Category: `cat.enumerated_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catenumerated_sets-enumeratedsets) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [enumeration.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/enumeration.cas). Required closure: Selected ranking and inverse maps, positions and order; [045-countable-sets](../045-countable-sets/spec.md)@0 and [001-sets](../001-sets/spec.md)@0 for finite rankings; the named ℤ/ℚ domain uses Sets@2. The finite actions do not require the named or polynomial domains.

**@1.** [finite-sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/finite-sets.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual finite progression/singleton ranking → actual primitive/selection value; [001-sets](../001-sets/spec.md)@4/@5.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

**Additional source demand (#10).** [Object discovery and selected carrier transport](https://github.com/dzackgarza/cas-dsl/blob/d89b416/tests/category-versions/object-discovery.cas) requires selected residue, finite-product, denumerable-product and transported rankings, including the singleton empty power. This additional consumer is post-baseline.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), n∈ℕ, selected RankingData X (Fin n) or RankingData X ℕ (actual rank/unrank with inverse laws), construct the declared object of EnumeratedSets with that encoding. Enumerated ℕ and the required named ℤ/ℚ rankings use the actual selected Denumerable equivalences. | obj.enumerated_sets.ranked_fin, obj.enumerated_sets.ranked_countable, obj.enumerated_sets.naturals; required named Denumerable ranking objects using actual equivalences. |
| @0 | For E∈Ob(EnumeratedSets), Pos(E)={n∈ℕ: the chosen decoder is realized at n} as the actual enumerated object. indexMap_E: E⟶_EnumeratedSets EnumeratedNaturals, rank/indexOf denote its action at a point; nthMap_E:Pos(E)⟶_EnumeratedSets E; le_E:EnumeratedSetCat.of(U(E)×U(E))⟶_EnumeratedSets EnumeratedSetCat.of(Prop), the comparison of the two selected indices. Here EnumeratedSetCat.of uses the actual declared construction of an enumerated object, including the chosen enumeration; the underlying set of the codomain is Ω. Results use the actual underlying point types. | obj.enumerated_sets.realized_positions; op.enumerated_sets.ranked.rank, op.enumerated_sets.ranked.index_of, op.enumerated_sets.ranked.nth, op.enumerated_sets.ranked.le. |
| @0 | The actual forgetful functors EnumeratedSets⥤Sets and EnumeratedSets⥤CountableSets on E and its maps. | clf.sets.enumerated and fun.sets.enumerated_to_countable. **Original source demand:** `clf.sets.enumerated`: [N25.1](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L542). |
| @0 | For selected encoding enc:X↪ℕ and decoder inverse on Pos(X)=im enc, actual encode/decode and both inverse equations on Pos(X). Decide realization of positions in the admitted finite and named rankings; a failed decoder outside Pos(X) is not a point of X. A ranking r:X≅Fin(n) or X≅ℕ compares enc with its actual inclusion. Two encodings of X have comparison enc′∘decode:Pos(X)→Pos′(X) with inverse; order depends on the selected encoding. | Actual EnumeratedSetCat and RankingData, not a chosen arbitrary sort order. |
| @1 | For an admitted singleton extent E, with actual singleton evidence, the unique ranking E≅Fin(1) determines its EnumeratedSets object. For an admitted progression with its selected index equivalence, the ranked object uses that equivalence, not the default CAS ordering. | Required named singleton and progression ranking constructions using the existing ranked object declarations; actual singleton/position evidence. |
| @1 | Extend the same realized-position, index, nth and relation maps and forgetful actions to these chosen rankings. | Same declarations; no arbitrary indexing of an unordered set. |
| @1 | Use the selected finite progression/singleton ranking and inverse. Do not replace the declared ranking of a given carrier with an arbitrary native enumeration. | spike/finite-sets.cas; spike/calculus-series.cas I06/I10. |

| @1 | For a chosen ranking r:X≅Fin(m), select the ranking of Vec(X,n)≅Fin(m^n) by mixed radix (last coordinate least significant). For a chosen ranking r:X≅ℕ and n>0, select the ranking of Vec(X,n)≅ℕ by increasing total factor rank and lexicographic order within each total. In either case use the selected factor and index maps; n=0 has its unique singleton ranking. The named residue ranking is the actual canonical representatives ZMod(p)≅Fin(p), p>0. | Actual RankingData on the declared set vector object; register the product and residue constructions. |
| @1 | For E with chosen ranking r:Y≅I and c:X≅Y, form the transported ranking r∘c.forward, with inverse c.inverse∘r⁻¹. Retain both maps and the actual realized-position extent. A positive-rank real module has no such natural-number ranking; the empty power has a singleton ranking even over an uncountable coefficient set. | Existing ranked object constructor with composed equivalence; actual c must be selected. |

## Version 0

Foundation/Rankings and CatalogueRegistration: ranked_fin, ranked_countable, naturals, realized_positions objects; ranked.rank, index_of, nth and le operations of cat.enumerated_sets. Require selected ranking data and realized positions. Register the named RankedIntegers() and RankedRationals() objects via RankingData X Nat whose ranking and inverse come from the Mathlib Denumerable equivalence. Use obj.enumerated_sets.ranked_fin/ranked_countable/naturals/realized_positions and op.enumerated_sets.ranked.rank/index_of/nth/le. The selected ranking, including its inverse, is a formal parameter and not an engine choice.

## Version 1

Extend the initial ranked finite and named countable domain to the selected progression and singleton extents. A singleton ranking is unique, with actual independent singleton evidence; use the actual realized positions and inverse ranking map. The primitive singleton choices of the rational polynomial workload use this interface.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.

The structural forget edge used by the original source routes is forget[clf.sets.enumerated]; it is the selected classifier projection, not a further native operation or an independent object search. **Original source demand:** `forget[clf.sets.enumerated]`: [N25.1](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L542).
