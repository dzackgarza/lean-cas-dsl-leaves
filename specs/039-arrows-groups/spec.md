# Arrows Groups category implementation

Category: `cat.arrows_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:G⟶_Groups H, Arrow.mk f∈Ob(Arr(Groups)). For selected arrows f,g, (a,b) is the morphism of arrows satisfying g∘a=b∘f. | Actual Arrow construction and commutative-square maps. |
| @0 | Kernel:Arr(Groups)⥤Subobjects(Groups), f↦(ker f↪G), actual induced subgroup square on maps; Codomain:Arr(Groups)⥤Groups sends f:G⟶H to H and a square (a,b) to b. | fun.arrows_groups.kernel, meth.group_arrow_kernel, fun.arrows_groups.codomain. Retain inclusion and original arrow. |
| @0 | For f:G→H compute im f↪H and the epi G↠im f, and coimage G/ker f with actual quotient hom. Return the canonical comparison G/ker f≅im f, [g]↦f(g), both directions. For a commuting square (a,b) from f to g, image map is restriction of b and coimage map is descent of a; include their comparison with the actual kernel maps. | Actual group first isomorphism theorem, image/kernel and normal-quotient data. |
| @0 | For a group hom f, decide mono/epi/iso on finite table/permutation domains by actual kernel/image; inverse is actual iso data, not a new map from equal orders. For y∈H the fibre f⁻¹(y) is empty off im f; otherwise a coset of ker f with selected representative when requested. Compute and return the actual subset of G and its inclusion. | Actual underlying map fibre and group normal kernel; Sets and Subobjects(Groups) interfaces. |
| @0 | For selected maps f,g:G→H, compute equalizer {x:f(x)=g(x)}↪G with mediator, and coequalizer H/N where N is normal closure of {f(x)g(x)⁻¹:x∈G}, with quotient/descents. For f:G→H,k:K→H, pullback group is {(x,y):f(x)=k(y)}≤G×K with both projections.  | Ordinary group universal properties. For infinite free presentations use admitted relation descriptions and supplied maps; exhaustive decisions on finite domains. |

## Version 0

**Formal interface required:** Groups; the registered category of arrows of groups in `Algebra/Subgroups.lean`, actual homomorphism endpoints and commutative squares, `fun.arrows_groups.kernel` and `meth.group_arrow_kernel`. Return the actual subgroup and its inclusion, and the induced kernel map on a square, with its compatibility data.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
