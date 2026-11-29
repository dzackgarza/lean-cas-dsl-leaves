# Core Sets category implementation

Category: `cat.core_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X,Y∈Ob(Sets) and an actual isomorphism e:X≅Y, CoreHom.mk(e) : X⟶_Core(Sets)Y. Its forward arrow f:X⟶Y and inverse g:Y⟶X satisfy g∘f=id_X, f∘g=id_Y. Composition uses those maps. | mor.core_sets.specified_iso; actual CoreHom and Iso components, with both inverse laws. |
| @0 | card : Core(Sets) ⥤ Cardinals=Disc(Cardinal); card(X)=⟨Cardinal.mk X⟩ ∈ Ob(Cardinals). For e:X≅Y, card(e):card(X)⟶_Cardinals card(Y), the arrow of equality of the two cardinals. | fun.sets.cardinality, meth.cardinality; retain exact cardinal object and the actual discrete arrow. |
| @0 | For finite X,Y, Iso(X,Y) is the actual subtype of Y^X on bijections, with inverse, evaluation and composition; decide nonemptiness and select an actual bijection on demand. With selected rankings of equal cardinal, compose rank and unrank. An isomorphism search is not an equality test on cardinalities. | FOUNDATIONS §§2,46,48; selected equivalence fibre. |
| @1 | coreRev_n : Fin(n)⟶_Core(Sets)Fin(n) with both arrows Fin.rev; TwoSubsets : Core(Sets)⥤Sets, X↦{A∈𝒫(X):card(A)=2}, e↦direct image along e.forward. The inverse action uses e.inverse. | `mor.core_sets.fin_rev`, `cmp.sets.fin_reversal`, `fun.core_sets.two_subsets` object/map actions. |
| @1 | Extend the finite isomorphism, inverse, composition, cardinality and direct-image actions to the stated finite subset and carrier domains, with equality of the actual whole maps. | Same declarations and whole-map equality. |
| @1 | For finite X of cardinal n, the enumeration fibre Iso(Fin(n),X) is a torsor under Sym(Fin(n)) by precomposition; given e,e′, its actual comparison permutation is e⁻¹∘e′. Products and coproducts act on supplied isomorphisms componentwise, retaining both inverse maps. | Actual presentation fibre and limit/colimit functoriality. |
| @2 | Aut : Core(Sets)⥤Groups and End : Core(Sets)⥤Monoids. Aut(X) is the group of invertible endomorphisms of X; End(X) is its endomorphism monoid. Along e:X≅Y each map acts by a↦e∘a∘e⁻¹. Retain Aut(X)≅Units(End(X)) in Groups. | `fun.core_sets.automorphisms`, `fun.core_sets.endomorphisms`, `cell.core_sets.automorphisms_units`; these later outputs do not gate the first finite extent/cardinality interface. |
| @2 | Extend card and its equality-arrow action to the selected named countable and finite algebraic objects, including ℚ[x] and ℚⁿ as sets. Their target remains Disc(Cardinal). | fun.sets.cardinality; actual selected carrier and finite/countable result. No general isomorphism search. |
| @2 | For finite X, End(X) and Aut(X) supply all endomorphisms and bijections, or exact finite presentations with actual evaluation, products and inverses. For named infinite carriers return only the admitted symbolic map objects and selected maps; no infinite-group enumeration is required. | Existing core invariants and their Monoid/Group interfaces. |

## Version 0

Explicit finite labeled carriers with supplied mutually inverse maps, including identities and composites. ConstructorRegistration supplies Core(Sets); Foundation/Cardinality supplies fun.sets.cardinality: Core(Sets) -> Cardinals. Use the actual finite native extent and its bijections, producing exact finite cardinal values. Co-develop Sets@0 and Cardinals@0. No isomorphism is synthesized from equal cardinalities.

## Version 1

Finite objects, selected finite subsets and their direct-image action under actual isomorphisms, including TwoSubsets on arbitrary admitted finite carrier sizes; Foundation/CoreIsomorphisms and TwoSubsets. Retain inverse, composition and the whole induced subset map, including equality of maps on the full selected domain.

## Version 2

Named countable carriers, polynomial and finite-dimensional vector spaces over the selected countable fields, finite algebraic parents, and actual cardinality actions required by their declared interfaces. Reuse the named presentations of Sets@2/3 and subsequent exact domains when admitted; return countably infinite cardinal only where the mathematical domain warrants it. Do not require general isomorphism search on arbitrary sets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
