# Core Sets category implementation

Category: `cat.core_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Explicit finite labeled carriers with supplied mutually inverse maps, including identities and composites. ConstructorRegistration supplies Core(Sets); Foundation/Cardinality supplies fun.sets.cardinality: Core(Sets) -> Cardinals. Use the actual finite native extent and its bijections, producing exact finite cardinal values. Co-develop Sets@0 and Cardinals@0. No isomorphism is synthesized from equal cardinalities.

## Version 1

Finite objects, selected finite subsets and their direct-image action under actual isomorphisms, including TwoSubsets on arbitrary admitted finite carrier sizes; Foundation/CoreIsomorphisms and TwoSubsets. Retain inverse, composition and the whole induced subset map, including equality of maps on the full selected domain.

## Version 2

Named countable carriers, polynomial and finite-dimensional vector spaces over the selected countable fields, finite algebraic parents, and actual cardinality actions required by their declared interfaces. Reuse the named presentations of Sets@2/3 and subsequent exact domains when admitted; return countably infinite cardinal only where the mathematical domain warrants it. Do not require general isomorphism search on arbitrary sets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
