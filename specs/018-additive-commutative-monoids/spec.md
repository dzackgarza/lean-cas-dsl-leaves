# Additive Commutative Monoids category implementation

Category: `cat.additive_commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | commutativeAdditiveMonoid(A;commutative addition) → AdditiveCommutativeMonoids; toAdditiveMonoid(A),toAdditiveMonoid(f). | Actual commutative additive structure; fun.additive_commutative_monoids.additive_monoid. |
| @0 | Addition and zero at the selected underlying additive monoid; finiteSum(X,A,S,f) at the selected commutative structure uses the Sets binder and its empty identity. | op.additive_monoids.add, declared zero, mor.sets.finite_sum and bind.sets.finite_sum through the selected action. Extend to later scalar/series parents without redefining the operation. |

## Version 0

The commutative additive structures of the initial scalar/vector domains, with fun.additive_commutative_monoids.additive_monoid and fun.rings.additive_commutative_monoid (Algebra/CommutativeMonoids). Retain the selected addition and zero. On finite-index families, the declared finite sum uses this operation, including the empty index set. Extend to admitted exact algebraic coefficients and formal series through their actual structural actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
