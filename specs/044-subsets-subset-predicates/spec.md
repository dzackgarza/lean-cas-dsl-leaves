# Subset predicates of subobjects category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.subsets.subset_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsubsetssubset_predicates) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [sets-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v0.cas), [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

**@1.** [functions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/functions.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For actual Elements(SubsetPredicatesFunctor) object (S,P), P:𝒫(ambient(S))⟶Ω and A:1⟶𝒫(ambient(S)), evaluate P∘A:1⟶Ω. On selected set_eq, this is A=range(i_S) in the actual ambient. | Actual Elements(ambientSubsetPredicates) object and typed predicate application, with fun.subsets.set_eq. Required evaluation/port exposure where needed. |
| @0 | For e:S≅T, transported P':𝒫(ambient(T))⟶Ω is A↦P(ambientEquiv(e)⁻¹[A]); the actual element-category arrow (S,P)⟶(T,P') projects to e. Projection:Elements(SubsetPredicatesFunctor)⥤Core(Subobjects(Sets)). | Actual elements construction and underlying ambientSubsetPredicates action at Core(Subobjects). |
| @0 | Evaluate the selected equality predicate at an actual subset point; retain its equality domain and the selected singleton extent when needed. | sets-v0.cas; integration normalized singleton; actual predicate elements. |
| @0 | At a common ambient X, subset inclusion A⊆B is the point of Ω determined by ∀x,x∈A⇒x∈B; equality is both inclusions. For an ambient iso a:X≅Y the actual map on subset arguments is direct image, and transport P′ is precomposition with its inverse. Compose the selected transports and compare equality predicates on their actual domain.  | Power-object core action and actual predicate naturality. |
| @1 | Extend predicate evaluation and transport to the selected named/image/progression/primitive-coset domains, using the same actual ambient and maps. | Same selected predicate; no arbitrary symbolic extensionality claim. |
| @1 | Extend evaluation and the fixed-ambient inclusion/equality decisions to the named symbolic subobjects (e.g. normalized arithmetic progressions and polynomial root supports). A proof or decision of arbitrary extensional equality is not available merely from a common finite description; only the admitted exact predicate domains are computed.  | Subobjects(Sets)@2 and actual symbolic-domain comparisons. |

## Version 0

Foundation/Subsets; elements category of the subset-predicate functor and fun.subsets.set_eq from Core(Subobjects(Sets)). Begin with finite selected subobjects and ambient; retain the comparison predicate and input.

## Version 1

The selected extensional equality predicates on named and admitted symbolic subobjects of Subobjects(Sets)@1/2. Use actual ambient inclusions and the declared finite/image/progression/primitive-coset decision domains; The two-sided integer coset, singleton and empty cases require exact inclusion in both directions and equality; do not compare symbolic print forms as mathematics.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
