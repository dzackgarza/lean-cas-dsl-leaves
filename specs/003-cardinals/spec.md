# Cardinals category implementation

Category: `cat.cardinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** `Cardinals`, `lit.cardinals`, finite cardinal values and their declared equality; the actual `fun.sets.cardinality : Core(Sets) ⥤ Cardinals` and `meth.cardinality` interpretation.

**Computational behavior:** Represent finite cardinal values exactly, with the declared finite-cardinal encoding and equality.

## Version 1

**Formal interface required:** Cardinals@0; actual countable and infinite cardinal values, `lit.cardinals`, required comparison/equality.

**Computational behavior:** Represent declared countable and other admitted infinite cardinal values without enumerating their carriers. Preserve the distinction between an engine infinity marker and an actual selected cardinal.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
