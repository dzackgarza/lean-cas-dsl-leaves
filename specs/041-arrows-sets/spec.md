# Arrows of sets category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.arrows_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [sets-maps-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-maps-v0.cas), [rx02-complete-core-action.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx02-complete-core-action.cas). Required closure: Actual arrow and square with its two endpoint maps, application and comparisons; [001-sets](../001-sets/spec.md)@0, [002-core-sets](../002-core-sets/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:X⟶_Sets Y, Arrow.mk f∈Ob(Arr(Sets)); an arrow to g:X'⟶Y' is (a:X⟶X',b:Y⟶Y') satisfying g∘a=b∘f. Domain and codomain functors return X,Y and a,b respectively; identities and composites use the actual squares. | ConstructorRegistration and actual Arrow category. Expose selected projections where demanded, otherwise use the formal arrow construction. |
| @0 | For a selected declared functor F:Sets⥤D, Arr(F):Arr(Sets)⥤Arr(D) sends f to F(f) and (a,b) to (F(a),F(b)). In particular the whole-subset action retains the square (f,f); it does not introduce another map evaluator. | ctor.arrow action on the selected functor; actual component maps, not independent graph evaluator. Underlying map primitives are Sets-owned. |
| @0 | For actual maps f:X→Y,g:X′→Y′, the mapping set of Arr(Sets) is the subobject of (X′)^X×(Y′)^Y satisfying g∘a=b∘f. Evaluate the source/target projections and decide the square equation on finite maps; composition uses both actual components. For a square whose components are bijections, its inverse uses their actual inverse maps. | FOUNDATIONS §§2,4.1; arrow category is Fun([1],Sets), not a pair of endpoint labels. |
| @0 | For selected maps/squares return their actual graph, image factorization and induced maps where demanded. The inverse map and pullback legs retain the actual endpoints; do not require a separate kernel-pair/coequalizer engine for the original graph/pullback cases. | sets-maps-v0.cas; RX02; finite_sets.cas. |
| @0 | For supplied finite graph inverses and selected point lifts use actual inverse/fibre data; distinguish an iso from equality of cardinality. | sets-maps-v0.cas; Core(Sets). |

## Version 0

Foundation/Maps and ConstructorRegistration; registered arrow-category construction and induced actions. Co-develop with Sets@0 on finite labeled domain/codomain, actual arrows and squares when demanded. Ordinary set-map primitives belong to Sets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
