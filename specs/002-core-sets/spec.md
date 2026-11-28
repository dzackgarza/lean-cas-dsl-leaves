# Core Sets category implementation

Category: `cat.core_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** `Core(Sets)`, its inclusion, actual isomorphism maps and the source of `fun.sets.cardinality` in `Foundation/Cardinality.lean`.

**Computational behavior:** Retain the actual forward and inverse maps of the selected finite isomorphism and its inclusion into Sets; the cardinality functor uses this selected interface.

## Version 1

**Formal interface required:** CoreSets@0, Sets@2; actual isomorphism arrows, inverses, core functor actions and direct image on selected finite subsets. Foundation/CoreIsomorphisms and TwoSubsets.

**Computational behavior:** Implement the selected direct image and composition on actual finite isomorphisms and subsets, retaining all inverse and defining maps.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
