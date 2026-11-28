# Quotients of fixed-ring modules category interface

Category: `cat.quotients_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | quotient(M,Q,p:M↠Q) → Quotients(Mod_R) with actual admitted epi; projection(Q) → Arr(Mod_R) containing p; codomain(Q) → Mod_R; their actions on quotient squares. | Actual quotient category in Modules/Operations; fun.quotients_modules.projection, fun.quotients_modules.codomain, meth.quotient_projection, meth.quotient_codomain. |
| @0 | desc(Q,g:M→N;g factors through p at the actual relation) → Q→N, with g=desc∘p; actual comparison/induced map for selected quotient presentations. | Use actual selected quotient/epi universal-property declaration at formal owner; if needed expose the mediator, not a guessed lift based on quotient dimension. |
| @1 | Extend the quotient, projection, codomain and mediator map domains to exact integral relation presentations and selected polynomial modules; retain actual relation and maps. | Same declared quotient operations; ordinary module coimage/cokernel computations are Arrows(Modules)-owned. |

## Version 0

Modules/Operations: quotient category; fun.arrows_modules.cokernel, fun.arrows_modules.coimage, fun.quotients_modules.projection and codomain. Start with finite-dimensional rational modules and selected exact quotient presentations; co-develop with module arrows/subobjects. Retain actual projection, source, codomain and induced maps.

## Version 1

Extend to the exact finitely presented integral and selected polynomial module quotient domains of Modules@1. Use the actual defining relation submodule and projection, coimage comparison and induced maps; the selected discriminant cokernel uses the declared integral quotient data, not a finite group reconstructed from its order.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
