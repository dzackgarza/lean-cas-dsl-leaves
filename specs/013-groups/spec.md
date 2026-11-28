# Groups category implementation

Category: `cat.groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Finite group tables with an admitted unit and inverse map, cyclic/residue additive group presentations and their actual maps, finite permutation groups of the selected finite carriers, and the units of the admitted finite residue and rational/matrix monoids. Use Algebra/FiniteGroups, CyclicQuotients, GroupMaps, Units: fun.groups.monoid, op.groups.inverse, obj.groups.cyclic_quotient, mor.groups.cyclic_quotient_aut_by_unit and the registered quotient/presentation maps. Preserve actual unit evidence and the selected group law, identity, forward/inverse maps and composition. Include the finite automorphism groups and their actual elements/actions required by Core(Groups)@0. Use native GAP/Sage group operations. Do not treat the residue ring's additive law as its multiplication.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
