# Module points category interface

Category: `cat.module_points`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Let U:TotalModules⥤Sets be the declared underlying functor. ModulePoints=Elements(U), objects ((R,M),x:1⟶U(R,M)). A morphism over f:(R,M)⟶_TotalModules(S,N) is the actual element-category arrow with U(f)∘x=y. Projection:Elements(U)⥤TotalModules acts on objects and these arrows. | Actual elements construction over total module underlying functor and fun.module_points.projection. Preserve selected point and scalar ring. |
| @1 | Extend Elements(U) and its projection to selected polynomial/integral/formed carrier points with their actual selected modules and scalar base. | Same elements construction; scalar action remains in Modules, not an independent point operation. |

## Version 0

ConstructorRegistration: Constructed.ModulePoints, the actual elements construction over the module underlying-set functor and fun.module_points.projection. Use selected module, scalar base and point when demanded; ordinary scalar and linear-map application remain in their registered owners.

## Version 1

Extend to the selected polynomial and exact integral/formed carrier points of Modules@1; retain actual module, base and point in the selected element construction and projection.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
