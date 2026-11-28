# Finite Sets category implementation

Category: `cat.finite_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** The actual finite classification and its forgetful action, for finite labeled extents of Sets@0 and their finite products/coproducts in Sets@1. Preserve the selected finite witness and actual finite maps. Foundation/FiniteObjects, Finiteness and the corresponding limit declarations.

## Version 1

**Formal interface required:** Version 0 with the named carriers and selected limits of Sets@2, including obj.finite_sets.fin, graph.finite_sets, and the actual created limits with their defining maps. Include the prior required square-bound extent and all named finite-domain cases.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
