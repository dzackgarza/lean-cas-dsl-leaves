# Boolean Algebras category implementation

Category: `cat.boolean_algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | powerBooleanAlgebra(X) → BooleanAlgebras on Set(X); forget(B) → U(B); forget(f) → actual Boolean homomorphism's set map. | obj.boolean_algebras.power_set, fun.boolean_algebras.forget. |
| @0 | union(B,a,b:U(B)) → U(B); intersection(B,a,b) → U(B); difference(B,a,b) → U(B); symmetricDifference(B,a,b) → U(B); subset(B,a,b) → Prop. | op.boolean_algebras.union, op.boolean_algebras.inter, op.boolean_algebras.diff, op.boolean_algebras.symm_diff, op.boolean_algebras.subset. For power objects these are actual set operations. |
| @0 | complement(B,a) → U(B), relative to selected top; bottom(B),top(B) → U(B), when demanded by selected set algebra. | Required expose selected Boolean complement and bounds, or derive by the registered difference and actual top/bottom; do not define relative to a different ambient. |
| @1 | Extend powerBooleanAlgebra and the five operations/complement/bounds to explicit finite subsets of admitted named ambient sets and specified symbolic subsets. | Same declarations and chosen ambient. Decision of subset/equality restricted to supported representations. |

## Version 0

The finite power object of a selected finite carrier is the admitted Boolean algebra (Foundation/PowerSets, obj.boolean_algebras.power_set and fun.boolean_algebras.forget). Wire union, inter, diff, symm_diff and subset under op.boolean_algebras.* on actual elements of that power object. Retain the ambient, actual subset members and native extensional equality; complement, when demanded, is relative to that ambient.

## Version 1

Extend the subset operations to explicit finite subsets of named countable or algebraic ambient sets, and the admitted symbolic progression/image/predicate subsets of Sets@4. Use the actual selected decidable domains of the predicate interfaces for membership/equality/subset; do not replace these with a propositional truth-table comparison divorced from the ambient.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
