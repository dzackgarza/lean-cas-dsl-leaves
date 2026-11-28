# Subobjects of bilinear modules category interface

Category: `cat.subobjects_bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | subobject(B,K,j:K↪B) → Subobjects(BilinModule(R,W)); subobjectMap(S,T,a,b; actual square) → Hom(S,T); domain(S) → BilinModule(R,W); inclusion(S) → Arr(BilinModule); their map actions. | Actual formed mono-arrow category; fun.subobjects_bilin_module.domain, fun.subobjects_bilin_module.inclusion, meth.bilin_module.inclusion. Retain underlying module inclusion and actual restricted pairing. |
| @0 | The selected restriction of B along an admitted ordinary module mono uses lift.bilin_module.restrict; the resulting actual formed mono is this subobject's input. | Lift remains owned by its declared source interface, not a duplicate subobject computation. |
| @1 | Extend subobject, domain, inclusion and square actions to actual change-value and successive restriction lift outputs with their selected parameter and comparison data. | Same declarations; lift.bilin_module.change_value_restriction and actual composite continuations supply the selected inputs. |

## Version 0

Modules/Bilinear/Valued/Kernels: actual formed-module subobject with selected inclusion, underlying module subobject and restricted form, fun.subobjects_bilin_module.domain and inclusion. Develop with actual BilinModule and arrow/lift interfaces using ordinary kernel/image foundations. Retain defining maps and witnesses.

## Version 1

Extend the selected formed subobjects to the actual successive change-value and restriction lifts of BilinModule@1. Retain every selected inclusion, ambient, pairing and underlying module map through the full prescribed continuations.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
