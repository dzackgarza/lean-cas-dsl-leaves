# Arrows of sets category interface

Category: `cat.arrows_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | arrow(f:X→Y) → Arr(Sets); square(f,g,a:X→X',b:Y→Y';g∘a=b∘f) → Hom_Arr(f,g); domain/codomain projections yield X,Y and a,b; identity/composition are those of actual squares. | ConstructorRegistration and actual Arrow category. Expose selected projections where demanded, otherwise use the formal arrow construction. |
| @0 | arrowMap(F,f),arrowMap(F,square) → Arr(D) for selected declared F:Sets→D; in particular whole-subset action with actual square. | ctor.arrow action on the selected functor; actual component maps, not independent graph evaluator. Underlying map primitives are Sets-owned. |

## Version 0

Foundation/Maps and ConstructorRegistration; registered arrow-category construction and induced actions. Co-develop with Sets@0 on finite labeled domain/codomain, actual arrows and squares when demanded. Ordinary set-map primitives belong to Sets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
