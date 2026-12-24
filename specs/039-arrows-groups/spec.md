# Arrows Groups category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.arrows_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catarrows_groups) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed); [rx03-complete-automorphism-arrows.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas). Required closure: Actual group hom → kernel inclusion → subgroup → finite cardinality; [013-groups](../013-groups/spec.md)@0, [040-subobjects-groups](../040-subobjects-groups/spec.md)@0.

**@1.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec). Required closure: Discriminant action map → kernel, image, comparison and selected lift; [013-groups](../013-groups/spec.md)@1, [040-subobjects-groups](../040-subobjects-groups/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:G⟶_Groups H, Arrow.mk f∈Ob(Arr(Groups)). For selected arrows f,g, (a,b) is the morphism of arrows satisfying g∘a=b∘f. | Actual Arrow construction and commutative-square maps. |
| @0 | Kernel:Arr(Groups)⥤Subobjects(Groups), f↦(ker f↪G), actual induced subgroup square on maps; Codomain:Arr(Groups)⥤Groups sends f:G⟶H to H and a square (a,b) to b. | fun.arrows_groups.kernel, meth.group_arrow_kernel, fun.arrows_groups.codomain. Retain inclusion and original arrow. **Original source demand:** `fun.arrows_groups.kernel`: [groups.kernel.identity_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L31); `meth.group_arrow_kernel`: [groups.kernel.identity_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L31). |
| @0 | For f:G→H retain the normal kernel, image inclusion and epi to the image, and the comparison G/ker f≅im f with both maps. Fibres of the underlying map are empty off the image and otherwise cosets of the kernel, with chosen lifts when requested. A commuting square induces actual image and kernel maps and the quotient descent. | Group first isomorphism theorem; GAP actual hom maps and selected quotient projection. |
| @1 | For the admitted research group homomorphism compute kernel and image inclusions, normal quotient G/ker f, and its actual comparison to im f, preserving induced square maps. | Research #8 induced discriminant action, stable subgroup; Groups@1. |
| @1 | For the selected map to a finite discriminant action group, decide and lift a point of its image when required by the prescribed lift procedure; retain the actual preimage fibre and kernel. | Research #8 lattice automorphism lifting; admitted group-map domains. |

## Version 0

**Formal interface required:** Groups; the registered category of arrows of groups in `Algebra/Subgroups.lean`, actual homomorphism endpoints and commutative squares, `fun.arrows_groups.kernel` and `meth.group_arrow_kernel`. Return the actual subgroup and its inclusion, and the induced kernel map on a square, with its compatibility data.

## Version 1

The homomorphisms induced on finite discriminant modules and supported integral matrix-group actions in #8. Supply kernel/image, normal quotient comparison and specified preimage operations; arbitrary infinite group homomorphism search is not admitted.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
