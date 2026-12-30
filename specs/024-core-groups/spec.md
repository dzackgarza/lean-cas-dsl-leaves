# Core Groups category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.core_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcore_groups) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [rx03-complete-automorphism-arrows.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas), [rx03-cyclic-automorphisms.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx03-cyclic-automorphisms.cas). Required closure: Actual Aut and End map with conjugation and selected inverse; [013-groups](../013-groups/spec.md)@0.

**@1.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec). Required closure: Discriminant action hom and kernel plus selected automorphisms and subgroup maps; [013-groups](../013-groups/spec.md)@1, [039-arrows-groups](../039-arrows-groups/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For G,H∈Ob(Groups), selected e:G≅H determines G⟶_Core(Groups)H, with actual inverse group homomorphisms and their composition. | Actual Core(GrpCat); use admitted isomorphism data, no inferred equality from order. |
| @0 | Aut:Core(Groups)⥤Groups and End:Core(Groups)⥤Monoids. Their objects are actual automorphism groups and endomorphism monoids; maps along e:G≅H are conjugation a↦e∘a∘e⁻¹. | con.automorphisms, fun.core_groups.automorphisms, fun.core_groups.endomorphisms. Actual whole homomorphism and inverse conjugation. **Original source demand:** `con.automorphisms`: [reconstructed_extensions_20261024.addition.rx03.complete_conjugation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas#L45). |
| @0 | Registered comparison Aut(G)≅Units(End(G)) in Groups and its inverse; Center:Core(Groups)⥤Subobjects(Groups), G↦(Z(G)↪G) and e↦its actual restriction to the center together with e on the ambient. | cell.core_groups.automorphisms_units, fun.core_groups.centers. Retain actual inclusion and comparison. The computed automorphism group elements expose their actual forward/backward maps in Groups. |
| @0 | For supplied group isomorphisms retain the actual forward and inverse homomorphisms and induced conjugation on End and Aut; use actual group actions on the selected points. | RX03; Core(Groups) actual functor action. |
| @0 | Aut(G) is the actual group of automorphisms and Iso(G,H) the bitorsor when inhabited; compute conjugation of a supplied automorphism and transport its actual subgroup action. For finite G the inner map g↦(x↦gxg⁻¹) has kernel the center and image Inn(G), with the quotient comparison. | Core invariant and actual group homs; basic finite group construction. |
| @1 | For the finite discriminant and admitted integral matrix groups of the research workloads, retain the actual automorphism/isometry group with generator action and induced homomorphisms, their images/kernels and selected subgroup comparisons. Do not request the automorphism group of an arbitrary infinite group. | Research #8; actual O(L)→O(q_L) and stable/restricted group actions. |

## Version 0

**Formal interface required:** Groups@0; actual group isomorphisms, inverse, automorphism object, conjugation and whole map action. Algebra/Automorphisms and AutomorphismArrows.

## Version 1

The actual automorphism and induced group maps used by #8. In particular the orthogonal group and its image on the discriminant module, kernel and preimages are selected group computations, not arbitrary abstract automorphism enumeration.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
