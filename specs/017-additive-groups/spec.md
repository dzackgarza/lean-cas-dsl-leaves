# Additive Groups category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.additive_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catadditive_groups) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas). Required closure: Negation and inverse laws on [016-additive-monoids](../016-additive-monoids/spec.md); selected abelian refinement for module use.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), a:X×X⟶X, z:1⟶X, neg:X⟶X satisfying additive group laws, construct the AddGrpCat object. Actual arrows preserve addition and zero. | Actual AddGrpCat; required finite-table and homomorphism constructor exposure. |
| @0 | For A∈Ob(AdditiveGroups), neg_A:U(A)⟶U(A); the functors AdditiveGroups⥤AdditiveMonoids and AdditiveGroups⥤Groups (multiplicative wrapper of the selected additive structure), with their actual object/map actions. | Required selected negation exposure; fun.additive_groups.additive_monoid, fun.additive_groups.to_groups; inverse uses actual group presentation if so derived. **Original source demand:** `fun.additive_groups.additive_monoid`: [reconstructed_extensions_20261024.complete.lift.formed_arrow_action](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L14); `fun.additive_groups.to_groups`: [reconstructed_extensions_20261024.complete.rx05.additive_cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx05-carrier-diamond.cas#L30). |
| @0 | The registered natural isomorphism of the two selected carrier functors on AdditiveGroups: each component is an isomorphism of Sets objects with its actual two arrows, natural in the actual group maps. | cell.additive_groups.carrier. Compare the carriers, not ring addition with multiplication. |
| @0 | Integer multiples use the actual inverse and selected addition. The actual forgetful map retains addition separately from multiplication. | algebra-v0.cas; numbers.cas; RX05. |
| @0 | For an admitted abelian additive group use the actual equivalence with ℤ-modules to interpret cyclic residue groups and the later finite integral module computations. Torsion, annihilator and rank use the module/ideal/cardinal targets, not a new group-size proxy. | RX03; spike/modules.cas; #7 mixed integral modules. |
| @0 | For the admitted finite table with its selected additive group operations, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | The selected free object on S and its unit, counit, generator extension, relabeling and quotient comparisons are the actual additive counterpart of the [multiplicative free-object interface](../013-groups/spec.md#version-0), transported by the Additive/Multiplicative equivalence for the corresponding structure. Addition and zero/negation exist exactly where that structure has them. | Actual equivalence on objects and maps and transported adjunction. |

## Version 0

Include the additive free construction and the transported defining maps on the same finite generator domains.

The additive groups of integers, rationals, finite residue and rational vector spaces with actual inverse and additive maps. Use fun.additive_groups.additive_monoid and fun.additive_groups.to_groups, with cell.additive_groups.carrier (Algebra/AdditiveOperations) and the actual admitted operation agreement. The explicit presentation as a multiplicatively written group may carry addition as its product; its actual map action must be retained. A ring's multiplication and addition remain different selected operations, even where the carrier comparison is an identity. Resolve the ambiguity with the declared operation bindings/comparisons or explicit selection, not an engine convention.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
