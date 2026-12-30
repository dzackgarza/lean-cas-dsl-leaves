# Additive Commutative Monoids category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.additive_commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catadditive_commutative_monoids-additivecommutativemonoids) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas), [composed.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/composed.cas), [fractions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/fractions.cas). Required closure: Commutative refinement of [016-additive-monoids](../016-additive-monoids/spec.md) and finite-family sum binder.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For A∈Ob(AdditiveMonoids) with commutative addition, use the actual additive commutative monoid object and the declared forgetful functor AdditiveCommutativeMonoids⥤AdditiveMonoids. | Actual commutative additive structure; fun.additive_commutative_monoids.additive_monoid. **Original source demand:** `fun.additive_commutative_monoids.additive_monoid`: [reconstructed_extensions_20261024.complete.rx09.degree_five](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx09-successor-series.cas#L29). |
| @0 | Use add_A:U(A)×U(A)⟶U(A), zero_A:1⟶U(A) via the actual underlying additive monoid. For finite S:1⟶𝒫_fin(X), the Sets-owned sumOver_S:U(A)^X⟶U(A) retains the selected additive commutative monoid parameter. | op.additive_monoids.add, declared zero, mor.sets.finite_sum and bind.sets.finite_sum through the selected action. Extend to later scalar/series parents without redefining the operation. |
| @0 | Arbitrary finite indexed sums use the selected additive commutative monoid, with empty sum zero and naturality under selected homomorphisms. | composed.cas root sum; spike/linear-algebra.cas; series finite support. |
| @0 | For the admitted finite table with its selected commutative additive monoid operations, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | The selected free object on S and its unit, counit, generator extension, relabeling and quotient comparisons are the actual additive counterpart of the [multiplicative free-object interface](../021-commutative-monoids/spec.md#version-0), transported by the Additive/Multiplicative equivalence for the corresponding structure. Addition and zero/negation exist exactly where that structure has them. | Actual equivalence on objects and maps and transported adjunction. |

## Version 0

Include the additive free construction and the transported defining maps on the same finite generator domains.

The selected commutative coherence supplies the operation on arbitrary finite unordered index families; in the ordinary realization associativity, zero and commutativity give the comparison between all finite enumerations.

The commutative additive structures of the initial scalar/vector domains, with fun.additive_commutative_monoids.additive_monoid and fun.rings.additive_commutative_monoid (Algebra/CommutativeMonoids). Retain the selected addition and zero. On finite-index families, the declared finite sum uses this operation, including the empty index set. Extend to admitted exact algebraic coefficients and formal series through their actual structural actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
