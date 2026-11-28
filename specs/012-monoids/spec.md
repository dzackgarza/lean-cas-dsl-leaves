# Monoids category implementation

Category: `cat.monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | monoid(X,m,u;associativity and two-sided unit) → Monoids; hom(M,N,f;preserves m,u) → Hom(M,N). | Actual MonCat structure; required constructor exposure on supplied finite tables. |
| @0 | mul(M,x,y:U(M)) → U(M); one(M) → 1→U(M); toSemigroup(M),toSemigroup(f) → Semigroups. | op.monoids.mul, op.monoids.one, fun.monoids.semigroup. |
| @0 | power(M,x:U(M),n:ℕ) → U(M) through the selected natural-power map. | mor.sets.monoid_power is Sets-owned; no separate incompatible power. |
| @0 | units(M) → Groups on Mˣ, units(f:M→N) → group hom Mˣ→Nˣ; actual inclusion of unit values in M, with inverse data. | fun.monoids.units, meth.units; actual selected unit predicate/object and map of Algebra/Units. The group result has no arbitrary inverse for nonunits. |

## Version 0

Finite associative tables with a selected two-sided identity, and the multiplicative monoids of the concrete Z, Q and Z/n parents, n > 0. Use fun.monoids.semigroup, op.monoids.mul and op.monoids.one (Algebra/MonoidOperations), and the actual map actions. Multiplication maps M x M -> M and unit Fin(1) -> M are typed; a monoid does not supply arbitrary integer numerals or subtraction. Compose the selected product for nonnegative powers with the registered operation agreement; units are the result of fun.monoids.units in Groups, not all elements. Extend the same ports to later selected ring parents by their actual underlying actions.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
