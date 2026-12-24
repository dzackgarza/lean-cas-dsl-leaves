# Point predicates of subobjects category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.subsets.point_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [sets-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v0.cas), [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

**@1.** [functions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/functions.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Selected extent/inclusion and ambient core comparison; [006-subobjects-sets](../006-subobjects-sets/spec.md) and [001-sets](../001-sets/spec.md); actual predicate object and evaluation.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For an actual Elements(PointPredicatesFunctor) object (S,p), with p:ambient(S)⟶Ω, and x:1⟶ambient(S), evaluate p∘x:1⟶Ω. On the selected membership predicate this is x∈range i_S. | Actual Elements(ambientPredicates) object and typed function application, with declared membership predicate fun.subsets.contains. Required evaluation/port exposure where needed. |
| @0 | For e:S≅T and p:ambient(S)⟶Ω, its transport is p'=p∘ambientEquiv(e)⁻¹:ambient(T)⟶Ω. The element-category arrow (S,p)⟶(T,p') projects to the actual core arrow e. Projection:Elements(PointPredicatesFunctor)⥤Core(Subobjects(Sets)). | Actual elements construction and underlying ambientPredicates action at Core(Subobjects); do not compute an unrelated predicate. |
| @0 | Retain the truth extent of the selected membership predicate and its actual inclusion; evaluate at supplied points and finite extents. | finite_sets.cas; selected power objects. |
| @0 | For admitted same-ambient predicate combinations use pointwise Boolean operations and the actual classified subobjects. | finite_sets.cas; BooleanAlgebras and subset equality. |
| @1 | Extend predicate evaluation and transport to the admitted named, bounded, progression/image, root-support and included-domain points of the actual ambient sets. | Same predicate map, with supported exact decision domain; an undecided proposition is not false. |
| @1 | On the selected bounded arithmetic, polynomial-root and progression predicates evaluate the actual point and pullback membership. No decision procedure for arbitrary infinite subsets is required. | ellipses.cas; factorization.cas; spike/functions.cas. |

## Version 0

Foundation/Subsets; elements category of the point-predicate functor and fun.subsets.contains from Core(Subobjects(Sets)). On finite selected extents retain ambient, subobject, predicate and input point; decide through the declared interface.

## Version 1

Membership of the explicit named and admitted symbolic subobjects of Subobjects(Sets)@1/2, at their actual ambient points. Retain the predicate and selected inputs; use declared native decisions for finite, progression, bounded, root-support and included number-domain cases. For the integer affine-image domain decide membership exactly by the native congruence or singleton/empty predicate; unknown is a distinct outcome, not false.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
