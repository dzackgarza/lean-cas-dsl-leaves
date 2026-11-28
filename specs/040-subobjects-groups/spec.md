# Subobjects Groups category implementation

Category: `cat.subobjects_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** Groups and Arrows(Groups); the registered subobject category in `Algebra/Subgroups.lean`, actual subgroup inclusion and ambient group, `fun.subobjects_groups.domain` and `fun.subobjects_groups.inclusion`. Implement the required existing subgroup computations, including cardinality, finiteness, abelianness and commutativity at the selected forms, using the supplied subgroup and inclusion.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
