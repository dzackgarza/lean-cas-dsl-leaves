# Subset predicates of subobjects category interface

Category: `cat.subsets.subset_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | evaluate((S,P),A:Set(ambient(S))) → Prop, P the actual selected predicate; for set_eq, decide A=range(i_S). | Actual Elements(ambientSubsetPredicates) object and typed predicate application, with fun.subsets.set_eq. Required evaluation/port exposure where needed. |
| @0 | transport((S,P),e:S≅T) → (T, A↦P(ambientEquiv(e)⁻¹(A))) with actual element-category arrow; projection returns S. | Actual elements construction and underlying ambientSubsetPredicates action at Core(Subobjects). |
| @1 | Extend evaluation and transport to the admitted named/image/progression/primitive-coset subobjects using actual ambient inclusions and exact decidable comparisons. | Same selected predicate; no arbitrary symbolic extensionality claim. |

## Version 0

Foundation/Subsets; elements category of the subset-predicate functor and fun.subsets.set_eq from Core(Subobjects(Sets)). Begin with finite selected subobjects and ambient; retain the comparison predicate and input.

## Version 1

The selected extensional equality predicates on named and admitted symbolic subobjects of Subobjects(Sets)@1/2. Use actual ambient inclusions and the declared finite/image/progression/primitive-coset decision domains; do not compare symbolic print forms as mathematics.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
