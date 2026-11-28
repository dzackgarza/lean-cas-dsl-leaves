# Subobjects Sets category implementation

Category: `cat.subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | subobject(X,E,i:E↪X) → S:Subobjects(Sets); domain(S) → E; ambient(S) → X; inclusion(S) → i:E→X. | Actual mono-arrow object from Foundation/Subsets; fun.subobjects_sets.domain; expose selected arrow projections if not registered. i must be admitted mono. |
| @0 | square(S,T,a:E→E',b:X→X';b∘i=j∘a) → Hom_Subobjects(S,T); domain(square) → a; inclusion/ambient projections retain actual b and i,j. | Actual full subcategory of arrows on monos; mathematical square, no ambient inferred from carrier. |
| @0 | contains(S,x:X) → Prop; set_eq(S,A:Set(X)) → Prop via the selected Core(Subobjects) functors and evaluation in their target categories. | meth.contains, meth.set_eq; actual computations at fun.subsets.contains and fun.subsets.set_eq (Core(Subobjects)) and predicate element evaluation. |
| @1 | Extend subobject, domain, square and selected inclusion/predicate actions to named ambient domains, finite-image and pullback subobjects; transport by actual direct-image maps. | Same mono-arrow construction; selected Sets finite-subset/limit outputs. |
| @2 | Extend the contains/set_eq domains to the specified progression/image, root-support, included-number-system, bounded predicate and primitive-coset subobjects, retaining their actual ambient. | Same declared methods and their target predicates; no arbitrary infinite equality oracle. |

## Version 0

A finite explicit subset of a selected ambient in Sets@0/1 is an actual monomorphism with its domain, ambient and point inclusion. Use Foundation/Subsets, fun.sets.whole_subset and fun.subobjects_sets.domain. Co-develop the finite Core(Subobjects(Sets)) and point/subset predicate interfaces. Preserve the selected ambient for membership and extensional subset equality; compare extents in that ambient. Retain actual maps between selected subobjects when supplied.

## Version 1

Extend to named finite and countable ambient objects of Sets@2, explicitly finite subobjects, selected finite pullback/image/direct-image maps and TwoSubsets. Preserve actual inclusions and the full selected image maps, not only cardinality.

## Version 2

Extend the actual subobject and predicate interfaces to the explicit symbolic domains of Sets@4/5: bounded integer predicates, progression/image subobjects, root supports, included number systems, and primitive cosets with their selected ambient and membership/equality domains. Compute the declared predicates on these supported forms, without claiming general extensionality decision for arbitrary infinite subsets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
