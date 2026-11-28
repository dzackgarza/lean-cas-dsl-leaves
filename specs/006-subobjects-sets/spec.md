# Subobjects Sets category implementation

Category: `cat.subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

A finite explicit subset of a selected ambient in Sets@0/1 is an actual monomorphism with its domain, ambient and point inclusion. Use Foundation/Subsets, fun.sets.whole_subset and fun.subobjects_sets.domain. Co-develop the finite Core(Subobjects(Sets)) and point/subset predicate interfaces. Preserve the selected ambient for membership and extensional subset equality; compare extents in that ambient. Retain actual maps between selected subobjects when supplied.

## Version 1

Extend to named finite and countable ambient objects of Sets@2, explicitly finite subobjects, selected finite pullback/image/direct-image maps and TwoSubsets. Preserve actual inclusions and the full selected image maps, not only cardinality.

## Version 2

Extend the actual subobject and predicate interfaces to the explicit symbolic domains of Sets@4/5: bounded integer predicates, progression/image subobjects, root supports, included number systems, and primitive cosets with their selected ambient and membership/equality domains. Compute the declared predicates on these supported forms, without claiming general extensionality decision for arbitrary infinite subsets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
