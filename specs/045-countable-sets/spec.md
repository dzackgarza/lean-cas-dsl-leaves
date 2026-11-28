# Countable sets category interface

Category: `cat.countable_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets) with Countable X, the admitted CountableSets object retains X and its actual countability evidence. Its forget functor to Sets returns X and the actual underlying map. | clf.sets.countable and classifier forget; actual countability hypothesis. |
| @0 | FiniteSets⥤CountableSets and EnumeratedSets⥤CountableSets are the declared source-owned functors on objects and maps; no chosen enumeration follows from Countable X. | fun.sets.finite_to_countable, fun.sets.enumerated_to_countable, whose actions belong to their respective source categories. Countability supplies no chosen enumeration. |
| @0 | Cardinality uses Core(Sets)⥤Disc(Cardinal) on the actual forgotten carrier, returning an object of Cardinals. | meth.cardinality via declared underlying action. |

## Version 0

Foundation/CatalogueRegistration; clf.sets.countable and its forgetful action, with actual finite and named countable carrier evidence. Co-develop with Sets@2 and Cardinals@1. Countability is a property, not a chosen index order.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
