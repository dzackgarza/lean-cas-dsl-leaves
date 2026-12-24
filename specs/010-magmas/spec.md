# Magmas category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.magmas`. **Original source demand:** `cat.magmas`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catmagmas) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas). Required closure: Selected carrier, binary operation and actual hom action; [001-sets](../001-sets/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

The independent [free-algebraic-constructions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/free-algebraic-constructions-v0.cas) exercises the corresponding free, product and quotient domain; the native-source demand and actual implementation comparisons are in [research.md](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), m:X×X⟶X, (X,m)∈Ob(Magmas) in the actual total of the binary-operation classifier. For (Y,n), f:X⟶Y satisfying f∘m=n∘(f×f) determines (X,m)⟶_Magmas(Y,n). | clf.sets.binary_operation total category and actual map law; required selected finite-table constructor exposure. **Original source demand:** `clf.sets.binary_operation`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22). |
| @0 | For M∈Ob(Magmas), its selected binary operation m_M:U(M)×U(M)⟶U(M). The classifier forget functor Magmas⥤Sets acts on M and its actual multiplication-preserving arrows. | Required general magma operation and agreement with selected monoid multiplication; clf.sets.binary_operation classifier-forget object/map action. No associativity or unit required. |
| @0 | Evaluate a selected binary operation on its actual two inputs; a parenthesized composite is an actual composite of such evaluations. | algebra-v0.cas nonassociativity; FOUNDATIONS 8.1/8.5. |
| @0 | A magma homomorphism is a supplied map preserving the selected binary operation. Check the finite-table relation when admission requires it; compose and evaluate the actual map. | algebra-v0.cas GroupMap; RX05 actual forgetful map action. |
| @0 | For the admitted finite table with its selected binary operation, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | For a finite selected index set S, F_Mag(S) is the free magma on S: the set of finite nonempty binary trees with leaves in S and product grafting. For any selected M, Hom_Mag(F_Mag(S),M) ≃ Hom_Sets(S,U(M)); the unit includes a single leaf, and the transpose evaluates the tree by the actual selected operation. A map S→T induces relabeling, and the counit evaluates trees whose labels are points of U(M). Retain these maps, including their equations on generators. Empty S gives the empty magma in the ordinary realization admitting empty magmas. | The free binary-tree presentation and its actual adjunction; expose the selected existing formal free construction or define it by the binary-tree inductive type and structural recursion. [GAP FreeMagma and external representation](https://docs.gap-system.org/doc/ref/chap36.html). |

## Version 0

Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object.

Finite supplied operation tables and their actual multiplication, homomorphism and map action; use the same operation along the declared forgetful comparison. A nonassociative table stays nonassociative (algebra-v0.cas).

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.

The structural forget edge used by the original source routes is forget[clf.sets.binary_operation]; it is the selected classifier projection, not a further native operation or an independent object search. **Original source demand:** `forget[clf.sets.binary_operation]`: [calculus.integral_sine](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/calculus.cas#L14).
