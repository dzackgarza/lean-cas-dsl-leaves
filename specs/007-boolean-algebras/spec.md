# Boolean Algebras category implementation

Category: `cat.boolean_algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

The finite power object of a selected finite carrier is the admitted Boolean algebra (Foundation/PowerSets, obj.boolean_algebras.power_set and fun.boolean_algebras.forget). Wire union, inter, diff, symm_diff and subset under op.boolean_algebras.* on actual elements of that power object. Retain the ambient, actual subset members and native extensional equality; complement, when demanded, is relative to that ambient.

## Version 1

Extend the subset operations to explicit finite subsets of named countable or algebraic ambient sets, and the admitted symbolic progression/image/predicate subsets of Sets@4. Use the actual selected decidable domains of the predicate interfaces for membership/equality/subset; do not replace these with a propositional truth-table comparison divorced from the ambient.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
