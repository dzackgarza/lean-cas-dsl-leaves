# Core of subobjects of sets category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.core_subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcore_subobjects_sets) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [sets-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v0.cas), [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

**@1.** [functions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/functions.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For S,T∈Ob(Subobjects(Sets)), e:S≅T determines the arrow in Core(Subobjects(Sets)), retaining its two squares. The ambient and domain components induce the actual isomorphisms ambient(S)≅ambient(T), domain(S)≅domain(T) in Sets. | Actual Core of the mono-arrow category; Foundation/Subsets ambientEquiv and selected projections. |
| @0 | PointPredicatesFunctor:Core(Subobjects(Sets))⥤Sets, S↦Ω^ambient(S), e↦p↦p∘ambientEquiv(e)⁻¹; SubsetPredicatesFunctor sends S↦Ω^𝒫(ambient(S)), e↦P↦(A↦P(ambientEquiv(e)⁻¹[A])). These are the actual predicate-set functors. | fun.subsets.point_predicates, fun.subsets.subset_predicates; use actual ambient equivalence and inverse transport. |
| @0 | Contains:Core(Subobjects(Sets))⥤Elements(PointPredicatesFunctor), S↦(S,p_S:ambient(S)⟶Ω) with p_S(x)=(x∈range i_S). SetEq:Core(Subobjects(Sets))⥤Elements(SubsetPredicatesFunctor), S↦(S,P_S:𝒫(ambient(S))⟶Ω) with P_S(A)=(A=range i_S). Map actions are the actual lifted core isomorphism arrows preserving these predicates. | fun.subsets.contains, fun.subsets.set_eq. These are predicate-valued functor actions, not Boolean operations on a subobject with no argument. |
| @0 | An isomorphism of the selected subobjects is an actual commuting pair of isomorphisms. Over a fixed ambient, equality of the extent gives the selected comparison over id. | RX02 whole subset map; subobject membership/equality. |
| @0 | Transport the actual subset and inclusion along the selected ambient iso; cardinality is that of the domain of the subobject. | RX02; actual core functors. |
| @1 | Extend the same functors and comparisons to selected named/symbolic subobjects, with actual ambient and inclusion maps. | Same declared domains/transport; native decisions evaluated at actual points or subset arguments in target categories. |
| @1 | For named and symbolic ambient isos, extend transport of selected subsets, predicate elements and fixed-ambient equality to the supported actual map/domain representations. Do not infer arbitrary ambient isomorphisms by symbolic cardinal invariants. | Core(Sets) and Subobjects(Sets)@2 actual supported comparisons. |

## Version 0

Foundation/Subsets; actual Core(Subobjects(Sets)), selected ambient, inclusion and forward/inverse isomorphisms. Required with the finite restriction of Subobjects(Sets)@0, not after completed Sets. Membership and equality functors land in the declared point/subset predicate element categories.

## Version 1

Actual selected isomorphisms of named and admitted symbolic subobjects with the same ambient/map data as Subobjects(Sets)@1/2. For the affine integer-image comparison retain the common ambient and actual comparison over its identity even when the original maps differ. Preserve inverse and inclusion compatibility; the actual contains/set_eq functor actions use their declared point/subset predicate targets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
