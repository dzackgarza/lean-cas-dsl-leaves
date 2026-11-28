# Semirings category implementation

Category: `cat.semirings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Natural numbers and the selected semiring views of integer, rational and finite residue rings. Use num.semirings, obj.semirings.naturals, op.semirings.add/mul/pow, fun.semirings.forget and fun.semirings.monoid, with cell.semirings.carrier. Retain additive/multiplicative monoid structures and their actual identities and morphism actions. A nonnegative numeral is its admitted unit-sum map, and a natural power uses the selected multiplication. Extend these same interfaces to the selected later ring parents by the actual declared actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
