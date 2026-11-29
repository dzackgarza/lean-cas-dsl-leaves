# Commutative Monoids category implementation

Category: `cat.commutative_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a commutative monoid structure on a selected M, the corresponding actual CommutativeMonoids object and its functor to Monoids on objects and arrows. | Actual commutative monoid structure, fun.commutative_monoids.monoid. |
| @0 | Use mul_M:U(M)×U(M)⟶U(M), one_M:1⟶U(M), and power_M:U(M)×ℕ⟶U(M) at the actual monoid. For S:1⟶𝒫_fin(X), the Sets binder productOver_S:U(M)^X⟶U(M) has the selected commutative parameter. | op.monoids.mul, op.monoids.one, mor.sets.monoid_power, mor.sets.finite_product and bind.sets.finite_product; selected admitted domains as parent versions extend. |
| @0 | The selected commutative multiplication extends to all finite indexed families, with unit empty. Free commutative monoid on S is ℕ^(S) under multiplicity addition, with letter insertion and universal extension by products. For a finite family in an admitted monoid, compute generated submonoid and its actual inclusion, and the chosen factorization fibre in the free commutative monoid. | Actual commutative operadic action and free commutative monoid. |
| @0 | For M commutative, divisibility preorder a≼b iff ∃c,b=ac; the factor fibre is {c∈M:b=ac}. Associates quotient by mutual divisibility is a poset; for cancellative monoids mutual divisibility is unit association. On selected UFD multiplicative monoids, gcd/lcm are meets/joins of divisibility classes (including the admitted zero conventions), with generator normalization through its chosen fibre. Do not replace general UFD divisibility gcd by ideal generation. | Actual divisibility relation and associate quotient; Ideals for the Bézout comparison. |
| @0 | Group completion of commutative M by pairs (a,b) modulo ∃e,ade=cbe, with actual universal map M→M^gp and descent of maps to abelian groups; use the selected ℕ multiplicative/additive-role and admitted cancellative submonoid domains, or finite tables. | Actual Grothendieck group completion; distinct from units. |

## Version 0

The selected commutative coherence supplies the operation on arbitrary finite unordered index families; in the ordinary realization associativity, one and commutativity give the comparison between all finite enumerations.

The selected commutative multiplicative monoids of integers, rationals, residue rings and admitted polynomial/field parents as those parent versions become available. Use fun.commutative_monoids.monoid and fun.commutative_rings.multiplicative_commutative_monoid. Preserve actual multiplication, unit, commutativity evidence and map actions; finite products use the declared finite-product binder at the supplied structure. Do not apply this commutative structure to general square matrix multiplication.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
