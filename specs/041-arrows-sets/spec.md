# Arrows of sets category interface

Category: `cat.arrows_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:X⟶_Sets Y, Arrow.mk f∈Ob(Arr(Sets)); an arrow to g:X'⟶Y' is (a:X⟶X',b:Y⟶Y') satisfying g∘a=b∘f. Domain and codomain functors return X,Y and a,b respectively; identities and composites use the actual squares. | ConstructorRegistration and actual Arrow category. Expose selected projections where demanded, otherwise use the formal arrow construction. |
| @0 | For a selected declared functor F:Sets⥤D, Arr(F):Arr(Sets)⥤Arr(D) sends f to F(f) and (a,b) to (F(a),F(b)). In particular the whole-subset action retains the square (f,f); it does not introduce another map evaluator. | ctor.arrow action on the selected functor; actual component maps, not independent graph evaluator. Underlying map primitives are Sets-owned. |
| @0 | For actual maps f:X→Y,g:X′→Y′, the mapping set of Arr(Sets) is the subobject of (X′)^X×(Y′)^Y satisfying g∘a=b∘f. Evaluate the source/target projections and decide the square equation on finite maps; composition uses both actual components. For a square whose components are bijections, its inverse uses their actual inverse maps. | FOUNDATIONS §§2,4.1; arrow category is Fun([1],Sets), not a pair of endpoint labels. |
| @0 | For f:X→Y compute the graph mono X↪X×Y, image factorization X↠im f↪Y and kernel-pair pullback X×_Y X with its projections. The coequalizer of the kernel-pair projections compares canonically with im f. Give the induced maps of graph, image and kernel-pair on commuting squares, retaining the actual comparison. Initially finite graph presentations. | Actual ordinary regular image/kernel-pair calculus, Sets and Subobjects(Sets). |
| @0 | Evaluate the property classifiers mono/epi/iso of arrows and the actual lifting fibre of a point of Y to X. The inverse and section choices belong to the appropriate selected classifier; decide the finite-domain predicates via fibres.  | Actual map classifiers, not separate arrow-specific set operations. |

## Version 0

Foundation/Maps and ConstructorRegistration; registered arrow-category construction and induced actions. Co-develop with Sets@0 on finite labeled domain/codomain, actual arrows and squares when demanded. Ordinary set-map primitives belong to Sets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
