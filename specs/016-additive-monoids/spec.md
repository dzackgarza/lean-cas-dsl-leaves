# Additive Monoids category implementation

Category: `cat.additive_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | additiveMonoid(X,add,z;associativity,unit laws) → AdditiveMonoids; additiveMap(A,B,f;preserves add,zero) → Hom(A,B); vectors(R,n) → additive monoid Rⁿ. | Actual AddMonCat constructor exposure; obj.additive_monoids.vectors. |
| @0 | add(A,x,y:U(A)) → U(A); zero(A) → 1→U(A); forget(A),forget(f) → Sets; toAdditiveSemigroup(A),toAdditiveSemigroup(f). | op.additive_monoids.add, fun.additive_monoids.underlying; required zero and actual additive-semigroup projection where absent. |
| @0 | Finite sums on the selected commutative refinement use the Sets-owned declared binder, including empty sum; no multiplication follows from this interface. | bind.sets.finite_sum at its declared AdditiveCommutativeMonoids parameter. |

## Version 0

Concrete additive natural, integer, rational, finite residue and finite-dimensional rational vector parents, as well as the supplied associative finite additive tables with zero. Use op.additive_monoids.add, fun.additive_monoids.underlying and obj.additive_monoids.vectors. Retain actual additive operation and zero; establish the registered nullary zero and actual semigroup/magma projections if needed by the selected domains. Finite sums use the actual identity and additive structure through the declared binder; no product of vectors is inferred.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
