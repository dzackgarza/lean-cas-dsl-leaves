# Subobjects Groups category implementation

Category: `cat.subobjects_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For G∈Ob(Groups) and H:Subgroup G, the mono-arrow (H↪G)∈Ob(Subobjects(Groups)). Alternating(n)=(Alt(Fin n)↪Sym(Fin n)), kernel(f)=(ker f↪G), center(G)=(Z(G)↪G) for f:G⟶H, are the actual subgroup objects. | obj.subgroups.subgroup, obj.subgroups.alternating, obj.subgroups.kernel, obj.subgroups.center; compute on supplied group/subgroup presentation. |
| @0 | For G∈Ob(Groups), X∈Ob(Sets), action homomorphism ρ:G⟶_Groups Sym(X) (the group Equiv.Perm X) and x:1⟶X, stabilizer is the subgroup object ({g∈G:ρ(g)(x)=x}↪G), with its actual ambient. | obj.subgroups.action_stabilizer. The supplied action and point are part of the mathematical input; no enumeration of unrelated group actions. |
| @0 | Domain:Subobjects(Groups)⥤Groups and Inclusion:Subobjects(Groups)⥤Arr(Groups), object and square actions on the selected subgroup. | fun.subobjects_groups.domain, fun.subobjects_groups.inclusion, meth.inclusion. |
| @0 | Decide the actual abelian/commutative/finiteness predicates via the selected group and set interfaces; card of the underlying domain is an object of Cardinals via the declared core functor. | prop.is_abelian, prop.is_commutative, prop.is_finite, meth.cardinality; no separate subgroup arithmetic. |

## Version 0

**Formal interface required:** Groups and Arrows(Groups); the registered subobject category in `Algebra/Subgroups.lean`, actual subgroup inclusion and ambient group, `fun.subobjects_groups.domain` and `fun.subobjects_groups.inclusion`. Implement the required existing subgroup computations, including cardinality, finiteness, abelianness and commutativity at the selected forms, using the supplied subgroup and inclusion.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
