# Finite Sets category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.finite_sets`. **Original source demand:** `cat.finite_sets`: [refinement.finite_product_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L12).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catfinite_sets-finitesets) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [sets-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v1.cas), [finite_sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/finite_sets.cas), [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Selected finite products/coproducts, created finite pullbacks with actual legs and mediators, and finite-set refinement; [001-sets](../001-sets/spec.md)@1, [003-cardinals](../003-cardinals/spec.md).

**@1.** [rx04-square-bound.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx04-square-bound.cas), [sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/sets.cas). Required closure: Underlying integer bound, then actual finite classifier and FiniteSubsets.admit; [001-sets](../001-sets/spec.md)@2.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For n∈ℕ, finiteFin(n)=FintypeCat.of(Fin n)∈Ob(FiniteSets). Admitted finite carrier X with its actual Fintype structure is a FintypeCat object in FiniteSets; its forgetful functor to Sets returns the carrier X and sends a finite-set morphism to its actual function. | obj.finite_sets.fin; clf.sets.finite and its forgetful action; formal finite witness. **Original source demand:** `clf.sets.finite`: [finite_sets.limit.pullback.card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/sets.cas#L59); `obj.finite_sets.fin`: [finite_sets.card.three](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/sets.cas#L52). |
| @0 | For X,Y∈Ob(FiniteSets) with decidable equality on U(X), and L∈List(U(X)×U(Y)) listing each first coordinate exactly once, graph.finite_sets denotes f:X⟶_FiniteSets Y with the prescribed function graph. | graph.finite_sets; actual total graph and finite endpoints. **Original source demand:** `graph.finite_sets`: [finite_sets.limit.pullback.card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/sets.cas#L59). |
| @0 | Finiteness is the mathematical property Finite X of X∈Ob(Sets); evaluate the selected declared decision and admit the refinement using the actual formal finite structure. | prop.is_finite; source mathematical classification; decision and proof admission distinct. **Original source demand:** `prop.is_finite`: [reconstructed_extensions_20261024.complete.rx04.ambient_not_finite](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx04-square-bound.cas#L23). |
| @0 | For selected finite product/coproduct diagrams in FiniteSets, return their actual finite apex objects and projections/injections in FiniteSets, and the selected mediating arrows. Use the actual public cone, defining maps and mediators produced by the declared limit-creation interface; obtain every constructor argument through those public APIs. | Selected limit creation through public operations and accepted comparisons; no duplicate generic set arithmetic. |
| @0 | For X finite, select a point of Iso(Fin(n),U(X)) when a finite enumeration is demanded, and retain both maps. The finite function object Y^X and power objects carry their actual finite refinement. Enumerate only through the selected finite structure. | Core(Sets), EnumeratedSets and FintypeCat. |
| @0 | The selected finite structures lift all finite diagram constructions of finite carriers (Sets@1), their legs, images, quotient maps and mediators. An enumeration is a further chosen equivalence with Fin(n), not the finiteness property. | Finiteness is closed under finite products, coproducts, subsets and quotients. Use the actual finite classifiers and their forgetful comparisons. |
| @0 | For f:X⟶_FiniteSets Z,g:Y⟶_FiniteSets Z, return the selected pullback cone in FiniteSets and its mediator, with the actual underlying cone and finite data. | `lift.finite_sets.pullbacks`, Limits/Lifts: selected creates-limits evidence, actual finite output, not enumeration-as-proof. |
| @0 | FiniteToCountable : FiniteSets⥤CountableSets with the actual carrier and map actions. | fun.sets.finite_to_countable; actual finite witness supplies the countability property. |
| @1 | Extend finite admission, graph construction and forgetful actions to the named finite objects and the actual finite limit outputs. | Same declarations. |
| @1 | For the selected bounded-square subobjects use their finite extents and actual classifier lifts. | finite_sets.cas; RX04. |
| @1 | The selected bounded-square extent is the actual finite object of integers satisfying its bound predicate, and its forgetful map compares it with that same extent. | obj.finite_sets.integer_square_bound; forget[clf.sets.finite]; RX04. **Original source demand:** `forget[clf.sets.finite]`: [finite_sets.limit.pullback.card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/sets.cas#L59); `obj.finite_sets.integer_square_bound`: [reconstructed_extensions_20261024.complete.rx04.cardinality](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx04-square-bound.cas#L8). |

## Version 0

Finite labeled extents of Sets@0/1, including empty extents, Fin(n), finite products/coproducts and created pullbacks with actual legs and mediators, with selected finite witness. Execute both original pullback assertions and the created-cone continuations in finite-diagrams-v1.cas. Use clf.sets.finite, its classifier forget, prop.is_finite, obj.finite_sets.fin and graph.finite_sets in Foundation/FiniteObjects and Finiteness. The finite graph data are the actual function, not an enumeration-dependent index function. Co-develop the finite part of CountableSets@0 and the existing FiniteToCountable functor on these same carriers and maps; named finite carriers extend this action at @1.

## Version 1

Extend to finite named domains and their selected constructions from Sets@2, and the registered integer square-bound extent with its finite witness and actual forgetting. The classifier uses mathematical evidence, not the success of a native enumeration.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
