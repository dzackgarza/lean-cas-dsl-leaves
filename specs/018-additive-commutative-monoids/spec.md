# Additive Commutative Monoids category implementation

Category: `cat.additive_commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For A∈Ob(AdditiveMonoids) with commutative addition, use the actual additive commutative monoid object and the declared forgetful functor AdditiveCommutativeMonoids⥤AdditiveMonoids. | Actual commutative additive structure; fun.additive_commutative_monoids.additive_monoid. |
| @0 | Use add_A:U(A)×U(A)⟶U(A), zero_A:1⟶U(A) via the actual underlying additive monoid. For finite S:1⟶𝒫_fin(X), the Sets-owned sumOver_S:U(A)^X⟶U(A) retains the selected additive commutative monoid parameter. | op.additive_monoids.add, declared zero, mor.sets.finite_sum and bind.sets.finite_sum through the selected action. Extend to later scalar/series parents without redefining the operation. |
| @0 | For additive commutative monoid A, arbitrary finite indexed sum including empty, independent of selected enumeration by associativity and commutativity; the actual hom action preserves these folds. Free commutative additive monoid on S is ℕ^(S), finitely supported natural multiplicities, with map S→ℕ^(S) at basis vectors and universal extension by finite sums.  | Commutative operadic action and free commutative monoid adjunction. |
| @0 | On finite presentations compute generated additive submonoid, homs and congruence quotient with projection; for the admitted cancellative domains, group completion is the universal abelian group on differences a−b, retaining the unit map A→A^gp and descent of additive maps into abelian groups. For general A use relation (a,b)~(c,d) iff ∃e,a+d+e=c+b+e.  | Actual commutative monoid group completion, initial ℕ→ℤ and finite tables; no implicit identification of A with its completion. |

## Version 0

The selected commutative coherence supplies the operation on arbitrary finite unordered index families; in the ordinary realization associativity, zero and commutativity give the comparison between all finite enumerations.

The commutative additive structures of the initial scalar/vector domains, with fun.additive_commutative_monoids.additive_monoid and fun.rings.additive_commutative_monoid (Algebra/CommutativeMonoids). Retain the selected addition and zero. On finite-index families, the declared finite sum uses this operation, including the empty index set. Extend to admitted exact algebraic coefficients and formal series through their actual structural actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
