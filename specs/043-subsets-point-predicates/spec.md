# Point predicates of subobjects category interface

Category: `cat.subsets.point_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | evaluate((S,p),x:ambient(S)) → Prop, p the actual selected predicate supplied by the element object; for contains, decide membership in range(i_S). | Actual Elements(ambientPredicates) object and typed function application, with declared membership predicate fun.subsets.contains. Required evaluation/port exposure where needed. |
| @0 | transport((S,p),e:S≅T) → (T,p∘ambientEquiv(e)⁻¹) with actual element-category arrow; projection returns the selected S. | Actual elements construction and underlying ambientPredicates action at Core(Subobjects); do not compute an unrelated predicate. |
| @1 | Extend evaluate and transport to the admitted named/bounded/progression/image/root-support/number-inclusion points, retaining actual selected predicate and argument. | Same predicate map, with supported exact decision domain; an undecided proposition is not false. |

## Version 0

Foundation/Subsets; elements category of the point-predicate functor and fun.subsets.contains from Core(Subobjects(Sets)). On finite selected extents retain ambient, subobject, predicate and input point; decide through the declared interface.

## Version 1

Membership of the explicit named and admitted symbolic subobjects of Subobjects(Sets)@1/2, at their actual ambient points. Retain the predicate and selected inputs; use declared native decisions for finite, progression, bounded, root-support and included number-domain cases. Unknown is a distinct outcome, not false.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
