# Semigroups category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.semigroups`. **Original source demand:** `cat.semigroups`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsemigroups) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas). Required closure: Associativity refinement of [010-magmas](../010-magmas/spec.md); ordered fold only after admission.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

The independent [free-algebraic-constructions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/free-algebraic-constructions-v0.cas) exercises the corresponding free, product and quotient domain; the native-source demand and actual implementation comparisons are in [research.md](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a magma (X,m) with associative m, construct the corresponding object of Semigroups, the total of the associativity classifier. Its maps are actual multiplication-preserving arrows of the underlying magmas. | clf.magmas.associative total category; expose the actual associative finite-table constructor and map if absent. **Original source demand:** `clf.magmas.associative`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22). |
| @0 | The classifier forget functor Semigroups⥤Magmas retains the actual chosen multiplication m_S:U(S)×U(S)⟶U(S) and the underlying morphism. Use that morphism for multiplication. | clf.magmas.associative forget; use Magmas@0, not a second multiplication algorithm. |
| @0 | On admitted finite tables the property is ∀x,y,z, m(m(x,y),z)=m(x,m(y,z)). The decision is a decision of this proposition, not a new Semigroup object or formal proof. | Registered classifier; computed decision distinct from evidence. |
| @0 | For a selected associative multiplication the nonempty ordered finite fold is its coherent finite-arity extension. A unit belongs to the monoid refinement. | algebra-v0.cas; RX05 and selected powers/folds. |
| @0 | For the admitted finite table with its selected associative binary operation, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | For finite S, the free semigroup F_Sg(S) has carrier the nonempty finite words in S with concatenation. Its adjunction Hom_Sg(F_Sg(S),M) ≃ Hom_Sets(S,U(M)) uses singleton-word inclusion and the unique nonempty ordered product extension. The map on a generator function relabels words. The comparison from the free magma on S forgets parentheses and is its associative quotient. For S empty the free semigroup is empty in the realization allowing empty semigroups. | Actual free-semigroup adjunction and associative quotient; [GAP FreeSemigroup](https://docs.gap-system.org/doc/ref/chap51.html). |

## Version 0

Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object.

Selected associative tables and their operation/fold action; admit associativity on actual finite tables and retain the structural functor to Magmas. No general semigroup-ideal or congruence computation is part of the initial workload.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.

The structural forget edge used by the original source routes is forget[clf.magmas.associative]; it is the selected classifier projection, not a further native operation or an independent object search. **Original source demand:** `forget[clf.magmas.associative]`: [calculus.integral_sine](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/calculus.cas#L14).
