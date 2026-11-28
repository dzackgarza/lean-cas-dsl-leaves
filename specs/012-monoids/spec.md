# Monoids category implementation

Category: `cat.monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), m:X×X⟶X and u:1⟶X satisfying associativity and both identity equations, construct the actual MonCat object. For M,N∈Ob(Monoids), f:U(M)⟶U(N) with product/unit preservation determines M⟶_Monoids N. | Actual MonCat structure; required constructor exposure on supplied finite tables. |
| @0 | For M∈Ob(Monoids), mul_M:U(M)×U(M)⟶U(M), one_M:1⟶U(M); toSemigroup:Monoids⥤Semigroups on actual objects and arrows. | op.monoids.mul, op.monoids.one, fun.monoids.semigroup. |
| @0 | The natural-power map power_M:U(M)×ℕ⟶U(M) belongs to the declared Sets morphism; evaluate it at the selected monoid. | mor.sets.monoid_power is Sets-owned; no separate incompatible power. |
| @0 | Units:Monoids⥤Groups, M↦the group of units M^× with multiplication and inverse of units, f↦Units.map(f). Retain actual unit values and the Sets inclusion U(Units(M))↪U(M). | fun.monoids.units, meth.units; actual selected unit predicate/object and map of Algebra/Units. The group result has no arbitrary inverse for nonunits. |

## Version 0

The admitted unital associative structure supplies the ordered finite-family product, including empty product one. In the higher ambient this uses its chosen associative operadic action; ordinary MonCat supplies its truncated realization.

Finite associative tables with a selected two-sided identity, and the multiplicative monoids of the concrete Z, Q and Z/n parents, n > 0. Use fun.monoids.semigroup, op.monoids.mul and op.monoids.one (Algebra/MonoidOperations), and the actual map actions. Multiplication maps M x M -> M and unit Fin(1) -> M are typed; a monoid does not supply arbitrary integer numerals or subtraction. Compose the selected product for nonnegative powers with the registered operation agreement; units are the result of fun.monoids.units in Groups, not all elements. Extend the same ports to later selected ring parents by their actual underlying actions.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
