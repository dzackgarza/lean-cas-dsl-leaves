# Subobjects Sets category implementation

Category: `cat.subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** Co-develop with Sets@0: registered subobjects, actual inclusion and extent, the structural fun.sets.whole_subset and fun.subobjects_sets.domain, and the selected predicate interfaces in Foundation/Subsets. The two structural directions are a mathematical cycle, not successive completion gates.

**Computational behavior:** For arbitrary finite labeled extents, retain the actual ambient and inclusion, and implement the selected whole-subset, extent, membership and equality routes. Reuse finite maps.

## Version 1

**Formal interface required:** Version 0 with the actual named carriers, maps and power objects of Sets@1/2, Core(Sets)@1 and FiniteSubsets/TwoSubsets. Preserve the map actions and equality with fixed ambient object, including the finite-image and admitted symbolic predicate-defined domains. This includes all previously required subobject cases.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
