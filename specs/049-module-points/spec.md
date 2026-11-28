# Module points category interface

Category: `cat.module_points`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | point(R,M,x:U(M)) → ModulePoints object ((R,M),x); pointMap((q,f),(x,y);U(q,f)(x)=y) → morphism of module points; projection((R,M),x) → (R,M); projection(pointMap) → (q,f). | Actual elements construction over total module underlying functor and fun.module_points.projection. Preserve selected point and scalar ring. |
| @1 | Extend point and projection/map action to admitted polynomial/integral/formed carrier points with their actual module and base. | Same elements construction; scalar action remains in Modules, not an independent point operation. |

## Version 0

ConstructorRegistration: Constructed.ModulePoints, the actual elements construction over the module underlying-set functor and fun.module_points.projection. Use selected module, scalar base and point when demanded; ordinary scalar and linear-map application remain in their registered owners.

## Version 1

Extend to the selected polynomial and exact integral/formed carrier points of Modules@1; retain actual module, base and point in the selected element construction and projection.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
