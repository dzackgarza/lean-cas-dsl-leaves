# Core Sets category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.core_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the contract generated from the accepted mathematical declarations under [MTH001](../../CONTRIBUTING.md) (co-developed for the initial joint release, released thereafter). Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcore_sets) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [sets-maps-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/sets-maps-v0.cas). Required closure: Both supplied inverse maps and cardinality action, including distinct parallel isomorphisms with the same endpoints and equal cardinal images, selected inverse maps and reverse-order inverse composition. Reject both a wrong-endpoint inverse and correctly typed bijections that are not mutual inverses; use the initial controls in [frontier A](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/category-versions.md#a-finite-mathematical-interface); [001-sets](../001-sets/spec.md)@0 and [003-cardinals](../003-cardinals/spec.md)@0.

**@1.** Finite Aut and its conjugation, label comparison and empty-carrier case are required by the pointed-core frontier; co-develop Groups@0. [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas), [rx02-two-subsets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-two-subsets.cas). Required closure: Actual Fin reversal → TwoSubsets functor map and inverse → compositions; [001-sets](../001-sets/spec.md)@1/@2.

**@2.** [sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/sets.cas), [enumeration.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/enumeration.cas). Required closure: Known countable named objects, and actual End/Aut comparison when selected; [045-countable-sets](../045-countable-sets/spec.md) and [013-groups](../013-groups/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X,Y∈Ob(Sets) and an actual isomorphism e:X≅Y, CoreHom.mk(e) : X⟶_Core(Sets)Y. Its forward arrow f:X⟶Y and inverse g:Y⟶X satisfy g∘f=id_X, f∘g=id_Y. For composable selected isomorphisms e:X≅Y and d:Y≅Z, composition retains d∘e and e⁻¹∘d⁻¹; equal endpoints do not identify distinct maps. | mor.core_sets.specified_iso; actual CoreHom and Iso components, with both inverse laws. |
| @0 | card : Core(Sets) ⥤ Cardinals=Disc(Cardinal); card(X)=⟨Cardinal.mk X⟩ ∈ Ob(Cardinals). For e:X≅Y, card(e):card(X)⟶_Cardinals card(Y), the arrow of equality of the two cardinals. | fun.sets.cardinality, meth.cardinality; retain exact cardinal object and the actual discrete arrow. **Original source demand:** `fun.sets.cardinality`: [composed.root_count](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/composed.cas#L9). |
| @0 | For supplied maps e:X→Y and d:Y→X with inverse laws, retain the actual isomorphism. When a supplied finite ranking is used, retain its inverse; selected ranking construction uses the corresponding finite part of EnumeratedSets@0, not a prerequisite for the initial supplied-graph release. No exhaustive bijection search is required. | sets-maps-v0.cas; EnumeratedSets; RX02. |
| @0 | Iso(X,Y) is the mapping object in the core. For finite X,Y compute nonemptiness from equal cardinality and select an actual bijection using supplied rankings when demanded. For supplied e,e′:X≅Y, their unique post- and precomposition displacements as core endomorphisms are e′e⁻¹ and e⁻¹e′ respectively; use ordinary composition and inverse. | Core mapping objects; original parity FR-066. Group-valued actions use @1. |
| @1 | coreRev_n : Fin(n)⟶_Core(Sets)Fin(n) with both arrows Fin.rev; TwoSubsets : Core(Sets)⥤Sets, X↦{A∈𝒫(X):card(A)=2}, e↦direct image along e.forward. The inverse action uses e.inverse. | `mor.core_sets.fin_rev`, `cmp.sets.fin_reversal`, `fun.core_sets.two_subsets; meth.two_subsets` object/map actions. **Original source demand:** `cmp.sets.fin_reversal`: [reconstructed_extensions_20261024.addition.rx02.actual_backward](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx02-complete-core-action.cas#L17); `meth.two_subsets`: [reconstructed_extensions_20261024.complete.rx02.cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx02-two-subsets.cas#L6); `mor.core_sets.fin_rev`: [reconstructed_extensions_20261024.addition.rx02.core_identity_action](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx02-complete-core-action.cas#L26). |
| @1 | Extend the finite isomorphism, inverse, composition, cardinality and direct-image actions to the stated finite subset and carrier domains, with equality of the actual whole maps. | Same declarations and whole-map equality. |
| @1 | Finite Aut : Core(Sets)⥤Groups on selected labeled finite sets (including the empty set, with trivial automorphism group); on a supplied isomorphism e use conjugation a↦e∘a∘e⁻¹, with the actual point comparison to bijections and its inverse. The left Aut(Y) and right Aut(X) actions on Iso(X,Y) use post- and precomposition, with the unique displacements above returned as points of the respective groups by the inverse point comparisons. Co-develop Groups@0 and Core(PointedSets)@0. | fun.core_sets.automorphisms; actual group/map interfaces and selected permutation comparisons. |
| @2 | Extend Aut : Core(Sets)⥤Groups to the further admitted domains and implement End : Core(Sets)⥤Monoids. Aut(X) is the group of invertible endomorphisms of X; End(X) is its endomorphism monoid. Along e:X≅Y each map acts by a↦e∘a∘e⁻¹. Retain Aut(X)≅Units(End(X)) in Groups. | `fun.core_sets.automorphisms`, `fun.core_sets.endomorphisms`, `cell.core_sets.automorphisms_units`; these later outputs do not gate the first finite extent/cardinality interface. |
| @2 | Extend card and its equality-arrow action to the selected named countable and finite algebraic objects, including ℚ[x] and ℚⁿ as sets. Their target remains Disc(Cardinal). Use CountableSets@0 for named scalars and finite powers, and CountableSets@1 only when polynomial and actual module carrier observations are supplied; those later carrier domains do not gate the named cardinal action. | fun.sets.cardinality; actual selected carrier and finite/countable result. No general isomorphism search. |

## Version 0

Explicit finite labeled carriers with supplied mutually inverse maps, including identities and composites. ConstructorRegistration supplies Core(Sets); Foundation/Cardinality supplies fun.sets.cardinality: Core(Sets) -> Cardinals. Use the actual finite native extent and its bijections, producing exact finite cardinal values. Co-develop Sets@0 and Cardinals@0. No isomorphism is synthesized from equal cardinalities. Admit an inverse only at the actual reversed endpoints with both inverse laws; do not choose another isomorphism with the same endpoints.

## Version 1

Finite objects, selected finite subsets and their direct-image action under actual isomorphisms, including TwoSubsets on arbitrary admitted finite carrier sizes; Foundation/CoreIsomorphisms and TwoSubsets. Retain inverse, composition and the whole induced subset map, including equality of maps on the full selected domain. Co-develop the finite Aut group and actual conjugation action with Groups@0, using the selected finite label bijection and its inverse; exercise pointed-stabilizers-v0.cas. No End or named countable carrier is required for this finite action.

## Version 2

Named countable carriers, polynomial and finite-dimensional vector spaces over the selected countable fields, finite algebraic parents, and actual cardinality actions required by their declared interfaces. Reuse the named presentations of Sets@2/3 and subsequent exact domains when admitted; return countably infinite cardinal only where the mathematical domain warrants it. Do not require general isomorphism search on arbitrary sets. The named countable cardinal action, including the mixed-product and empty-factor cases in mixed-products-v2.cas, co-develops with Sets@2 and Cardinals@1. Aut/End and polynomial/vector continuations have their own actual dependencies; their later computations are not prerequisites for these cardinal observations.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
