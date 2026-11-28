# Arrows Groups category implementation

Category: `cat.arrows_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | arrow(f:G→H) → Arr(Groups); square(f,g,a,b;g∘a=b∘f) → Hom_Arr(f,g). | Actual Arrow construction and commutative-square maps. |
| @0 | kernel(f) → Subobjects(Groups) (K↪G); kernel(square) → actual induced subgroup square; codomain(f) → H; codomain(square) → b. | fun.arrows_groups.kernel, meth.group_arrow_kernel, fun.arrows_groups.codomain. Retain inclusion and original arrow. |

## Version 0

**Formal interface required:** Groups; the registered category of arrows of groups in `Algebra/Subgroups.lean`, actual homomorphism endpoints and commutative squares, `fun.arrows_groups.kernel` and `meth.group_arrow_kernel`. Return the actual subgroup and its inclusion, and the induced kernel map on a square, with its compatibility data.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
