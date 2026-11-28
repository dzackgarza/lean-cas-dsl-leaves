# Subobjects Groups category implementation

Category: `cat.subobjects_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | subgroup(G,K≤G) → Subobjects(Groups) with actual inclusion; alternating(n:ℕ) → subgroup of Sym(Fin(n)); kernel(f:G→H) → subgroup with actual kernel inclusion; center(G) → subgroup of G. | obj.subgroups.subgroup, obj.subgroups.alternating, obj.subgroups.kernel, obj.subgroups.center; compute on supplied group/subgroup presentation. |
| @0 | stabilizer(G,action,x) → actual subgroup of G fixing x at the selected action. | obj.subgroups.action_stabilizer. The supplied action and point are part of the mathematical input; no enumeration of unrelated group actions. |
| @0 | domain(S) → Groups; inclusion(S) → Arr(Groups); domain(square),inclusion(square) → actual group/arrow maps. | fun.subobjects_groups.domain, fun.subobjects_groups.inclusion, meth.inclusion. |
| @0 | isAbelian(S),isCommutative(S),isFinite(S),cardinality(S) on admitted subgroup domains by the selected group/underlying-set route. | prop.is_abelian, prop.is_commutative, prop.is_finite, meth.cardinality; no separate subgroup arithmetic. |

## Version 0

**Formal interface required:** Groups and Arrows(Groups); the registered subobject category in `Algebra/Subgroups.lean`, actual subgroup inclusion and ambient group, `fun.subobjects_groups.domain` and `fun.subobjects_groups.inclusion`. Implement the required existing subgroup computations, including cardinality, finiteness, abelianness and commutativity at the selected forms, using the supplied subgroup and inclusion.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
