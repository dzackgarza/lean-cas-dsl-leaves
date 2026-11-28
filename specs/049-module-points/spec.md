# Module points category interface

Category: `cat.module_points`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Version 0

ConstructorRegistration: Constructed.ModulePoints, the actual elements construction over the module underlying-set functor and fun.module_points.projection. Use selected module, scalar base and point when demanded; ordinary scalar and linear-map application remain in their registered owners.

## Version 1

Extend to the selected polynomial and exact integral/formed carrier points of Modules@1; retain actual module, base and point in the selected element construction and projection.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
