# Core Sets category implementation

Category: `cat.core_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | specifiedIso(X,Y,e:X≅Y) → Hom_Core(X,Y); forward(e):X→Y; inverse(e):Y→X; compose(e:X≅Y,d:Y≅Z) → X≅Z | mor.core_sets.specified_iso; actual CoreHom and Iso components, with both inverse laws. |
| @0 | cardinality(X) → Cardinal; cardinality(e:X≅Y) → Hom_DiscreteCard(card(X),card(Y)) | fun.sets.cardinality, meth.cardinality; retain exact cardinal object and the actual discrete arrow. |
| @1 | `coreRev(n) → Core(Sets)(Fin(n),Fin(n))`; `twoSubsets(X) → TwoSubsets(X)` in Sets; `twoSubsetsMap(e:X≅Y) → TwoSubsets(X)→TwoSubsets(Y)` by direct image, with inverse map from e⁻¹. | `mor.core_sets.fin_rev`, `cmp.sets.fin_reversal`, `fun.core_sets.two_subsets` object/map actions. |
| @1 | Extend specifiedIso, inverse, composition, cardinality and induced direct images to all admitted finite subset/finite carrier isomorphisms. | Same declarations and whole-map equality. |
| @2 | `automorphisms(X) → Aut(X)` in Groups; `endomorphisms(X) → End(X)` in Monoids; both map actions along e:X≅Y by conjugation e∘(-)∘e⁻¹, on admitted finite carriers. Retain the actual comparison Aut(X)≅Units(End(X)). | `fun.core_sets.automorphisms`, `fun.core_sets.endomorphisms`, `cell.core_sets.automorphisms_units`; these later outputs do not gate the first finite extent/cardinality interface. |
| @2 | Extend cardinality and its map action to admitted named countable and finite algebraic carriers, including Q[x] and finite-dimensional Q-spaces. | fun.sets.cardinality; actual selected carrier and finite/countable result. No general isomorphism search. |

## Version 0

Explicit finite labeled carriers with supplied mutually inverse maps, including identities and composites. ConstructorRegistration supplies Core(Sets); Foundation/Cardinality supplies fun.sets.cardinality: Core(Sets) -> Cardinals. Use the actual finite native extent and its bijections, producing exact finite cardinal values. Co-develop Sets@0 and Cardinals@0. No isomorphism is synthesized from equal cardinalities.

## Version 1

Finite objects, selected finite subsets and their direct-image action under actual isomorphisms, including TwoSubsets on arbitrary admitted finite carrier sizes; Foundation/CoreIsomorphisms and TwoSubsets. Retain inverse, composition and the whole induced subset map, including equality of maps on the full selected domain.

## Version 2

Named countable carriers, polynomial and finite-dimensional vector spaces over the selected countable fields, finite algebraic parents, and actual cardinality actions required by their declared interfaces. Reuse the named presentations of Sets@2/3 and subsequent exact domains when admitted; return countably infinite cardinal only where the mathematical domain warrants it. Do not require general isomorphism search on arbitrary sets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
