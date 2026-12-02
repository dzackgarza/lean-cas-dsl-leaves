# Subobjects Sets category implementation

Category: `cat.subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the contract generated from the accepted mathematical declarations under [MTH001](../../CONTRIBUTING.md) (co-developed for the initial joint release, released thereafter). Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsubobjects_sets) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [sets-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v0.cas). Required closure: Extent/inclusion → predicate and comparison. [001-sets](../001-sets/spec.md)@0; [042-core-subobjects-sets](../042-core-subobjects-sets/spec.md)@0; [043-subsets-point-predicates](../043-subsets-point-predicates/spec.md)@0; [044-subsets-subset-predicates](../044-subsets-subset-predicates/spec.md)@0.

**@1.** [finite_sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/finite_sets.cas), [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas). Required closure: Extent/inclusion → predicate and comparison. [001-sets](../001-sets/spec.md)@1/@2; [007-boolean-algebras](../007-boolean-algebras/spec.md)@0.

**@2.** [functions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/functions.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas); [#7](https://github.com/dzackgarza/cas-dsl/issues/7) affine images. Required closure: Extent/inclusion → predicate and comparison. [001-sets](../001-sets/spec.md)@4/@5; [025-modules-r](../025-modules-r/spec.md) for primitive kernel.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X,E∈Ob(Sets), mono i:E↪X, S=(i:E⟶X,Mono i)∈Ob(Subobjects(Sets)), the actual full subcategory of Arrow(Sets) on monos. Its domain is E, ambient X, and inclusion i:E⟶X. Domain:Subobjects(Sets)⥤Sets. | Actual mono-arrow object from Foundation/Subsets; fun.subobjects_sets.domain; expose selected arrow projections if not registered. i must be admitted mono. **Original source demand:** `fun.subobjects_sets.domain`: [R03.1](https://github.com/dzackgarza/lean-cas-dsl/blob/9c7d438/notebooks/categorical-cas.ipynb). |
| @0 | For S=(i:E↪X), T=(j:E'↪X'), a:E⟶E', b:X⟶X' with b∘i=j∘a, the pair (a,b) is the actual arrow S⟶_Subobjects(Sets)T. Domain maps it to a; ambient maps it to b. | Actual full subcategory of arrows on monos; mathematical square, no ambient inferred from carrier. |
| @0 | For selected S, contains is the predicate ambient(S)⟶Ω, x↦x∈range(i_S); set_eq is the predicate 𝒫(ambient(S))⟶Ω, A↦A=range(i_S). Obtain them through the actual core and predicate-element functors; evaluating yields a point of Ω. | meth.contains, meth.set_eq; actual computations at fun.subsets.contains and fun.subsets.set_eq (Core(Subobjects)) and predicate element evaluation. **Original source demand:** `meth.set_eq`: [R03.1](https://github.com/dzackgarza/lean-cas-dsl/blob/9c7d438/notebooks/categorical-cas.ipynb). |
| @0 | Over a fixed X, the category of mono arrows with maps over id_X has a unique map S→T iff im(i_S)⊆im(i_T). Equality of extents gives the actual isomorphism over X. Intersection is pullback over X, union is image of the coproduct map, bottom 0↪X and top id_X; complement is the predicate-complement mono. | Actual fixed-ambient subobject poset realization, distinct from the total mono-arrow category. |
| @0 | At fixed ambient X, the subobject poset uses actual inclusions over id_X; the bottom is ∅↪X and top is id_X. Meet is pullback, join is image of the coproduct map, complement is the predicate-complement extent. Equality of images gives an actual isomorphism over X, with its inverse. | Mono-arrow fibre; Sets@1 and Boolean algebra of predicates; do not equate the total mono-arrow category with its fixed-ambient poset. |
| @1 | Extend the same actual mono-arrow objects, squares, domain/inclusion actions and predicates to named ambient sets and finite image/pullback subobjects; image transport uses the supplied map. | Same mono-arrow construction; selected Sets finite-subset/limit outputs. |
| @1 | For f:X→Y, pullback of T↪Y gives f⁻¹(T)↪X with its square; image of f∘i for S↪X gives f_!(S)↪Y with factor maps. The adjunction f_!⊣f⁻¹ on subobject posets retains the actual ambient maps, and composition compares the actual iterated constructions. | Sets image/pullback and ordinary subobject adjunction. |
| @2 | Extend the same predicates to the admitted symbolic subobjects (progressions, images, root supports, selected inclusions, bounded predicates, primitive cosets). Their ambient and inclusion are part of the actual object. | Same declared methods and their target predicates; no arbitrary infinite equality oracle. For empty, singleton and two-sided integer cosets the exact inclusion/equality decisions and selected affine image/preimage actions are required, including constant maps; see Sets@4 and the native research. |
| @2 | Extend fixed-ambient inclusion, meet/join/complement and admitted preimage/image to named symbolic progression, bounded, root-support and primitive-coset predicates. For p:X→Ω its classified extent is the actual subtype inclusion. Decidable equality is restricted to these mathematical predicate domains. | Power-object classification and actual predicate-element actions. |

## Version 0

A finite explicit subset of a selected ambient in Sets@0/1 is an actual monomorphism with its domain, ambient and point inclusion. Use Foundation/Subsets, fun.sets.whole_subset and fun.subobjects_sets.domain. Co-develop the finite Core(Subobjects(Sets)) and point/subset predicate interfaces. Preserve the selected ambient for membership and extensional subset equality; compare extents in that ambient. Retain actual maps between selected subobjects when supplied.

## Version 1

Extend to named finite and countable ambient objects of Sets@2, explicitly finite subobjects, selected finite pullback/image/direct-image maps and TwoSubsets. Preserve actual inclusions and the full selected image maps, not only cardinality.

## Version 2

Extend the actual subobject and predicate interfaces to the explicit symbolic domains of Sets@4/5: bounded integer predicates, progression/image subobjects, root supports, included number systems, and primitive cosets with their selected ambient and membership/equality domains. Compute the declared predicates on these supported forms, without claiming general extensionality decision for arbitrary infinite subsets.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
