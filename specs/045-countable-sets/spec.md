# Countable sets category interface

Category: `cat.countable_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | admitCountable(X;Countable X) → CountableSets; forget(X),forget(f) → Sets with actual carrier and map. | clf.sets.countable and classifier forget; actual countability hypothesis. |
| @0 | finiteToCountable(X),finiteToCountable(f) from the finite category; enumeratedToCountable(X),enumeratedToCountable(f) from the selected enumerated category. | fun.sets.finite_to_countable, fun.sets.enumerated_to_countable, whose actions belong to their respective source categories. Countability supplies no chosen enumeration. |
| @0 | cardinality(X) uses the selected Core(Sets) cardinality action on the actual underlying set and returns a finite or countable cardinal, not a ranking. | meth.cardinality via declared underlying action. |

## Version 0

Foundation/CatalogueRegistration; clf.sets.countable and its forgetful action, with actual finite and named countable carrier evidence. Co-develop with Sets@2 and Cardinals@1. Countability is a property, not a chosen index order.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
