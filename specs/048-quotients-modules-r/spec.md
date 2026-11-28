# Quotients of fixed-ring modules category interface

Category: `cat.quotients_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Version 0

Modules/Operations: quotient category; fun.arrows_modules.cokernel, fun.arrows_modules.coimage, fun.quotients_modules.projection and codomain. Start with finite-dimensional rational modules and selected exact quotient presentations; co-develop with module arrows/subobjects. Retain actual projection, source, codomain and induced maps.

## Version 1

Extend to the exact finitely presented integral and selected polynomial module quotient domains of Modules@1. Use the actual defining relation submodule and projection, coimage comparison and induced maps; the selected discriminant cokernel uses the declared integral quotient data, not a finite group reconstructed from its order.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
