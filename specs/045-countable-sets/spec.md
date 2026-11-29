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
| @0 | For a countable carrier X, its finite-or-denumerable refinement is a property on the admitted domain; decide finite versus infinite for the named ℕ,ℤ,ℚ, finite residue and polynomial/vector/product carriers. Cardinality is the finite cardinal or ℵ₀ under the actual countability evidence. An injection X→ℕ or bijection with ℕ (infinite case) is a selected presentation, retained with its actual maps and not a canonical enumeration. | Countability classifier, cardinal invariant and selected Encodable/Denumerable lift. |
| @0 | For countable X,Y, product and coproduct are countable via actual index encodings into ℕ² or ℕ⊔ℕ; finite products and countably indexed coproduct of a supplied countable family with chosen encodings have a countable lift. Subsets and images of countable sets are countable; a quotient uses its actual equivalence relation and selected representative/injection when needed. Preserve the actual maps and evidence; no arbitrary decidability of membership of countable subsets is implied. | Actual countable closure and selected enumeration data, Sets diagram constructions. |
| @0 | Compute countable presentation of finite sequences and finitely supported coefficient families over a named countable carrier and finite index, including polynomial rings and finite-dimensional vector sets. For vector sets over a finite field of size q on finite index n the cardinal is q^n; over a countably infinite field and positive n it is ℵ₀; for n=0 it is one. A polynomial algebra over any nonzero finite or countably infinite field on a nonempty finite variable set is countably infinite, since powers of one variable give an injection of ℕ and finite coefficient lists give countability. The zero-variable case is the coefficient field.  | Actual list/finite-support sets and countability comparison; distinguish countable from arbitrary product of countably many choices. |

## Version 0

Foundation/CatalogueRegistration; clf.sets.countable and its forgetful action, with actual finite and named countable carrier evidence. Co-develop with Sets@2 and Cardinals@1. Countability is a property, not a chosen index order.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
