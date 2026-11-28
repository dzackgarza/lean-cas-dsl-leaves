# Commutative Monoids category implementation

Category: `cat.commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | commutativeMonoid(M;commutative multiplication) → CommutativeMonoids; toMonoid(M),toMonoid(f) → actual monoid/hom. | Actual commutative monoid structure, fun.commutative_monoids.monoid. |
| @0 | mul,one and natural powers at the selected monoid; finiteProduct(X,M,S,f) uses the declared Sets binder with this commutative parameter, including empty product. | op.monoids.mul, op.monoids.one, mor.sets.monoid_power, mor.sets.finite_product and bind.sets.finite_product; selected admitted domains as parent versions extend. |

## Version 0

The selected commutative multiplicative monoids of integers, rationals, residue rings and admitted polynomial/field parents as those parent versions become available. Use fun.commutative_monoids.monoid and fun.commutative_rings.multiplicative_commutative_monoid. Preserve actual multiplication, unit, commutativity evidence and map actions; finite products use the declared finite-product binder at the supplied structure. Do not apply this commutative structure to general square matrix multiplication.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
