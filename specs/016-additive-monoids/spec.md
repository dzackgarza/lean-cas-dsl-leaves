# Additive Monoids category implementation

Category: `cat.additive_monoids`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), a:X×X⟶X and z:1⟶X satisfying associativity and both zero laws, construct the actual AddMonCat object. Its arrows preserve addition and zero. For A∈Ob(AdditiveMonoids), n∈ℕ, the pointwise additive monoid A^Fin(n)∈Ob(AdditiveMonoids). | Actual AddMonCat constructor exposure; obj.additive_monoids.vectors. |
| @0 | For A∈Ob(AdditiveMonoids), add_A:U(A)×U(A)⟶U(A); zero_A:1⟶U(A); forget:AdditiveMonoids⥤Sets and the actual projection to AdditiveSemigroups. | op.additive_monoids.add, fun.additive_monoids.underlying; required zero and actual additive-semigroup projection where absent. |
| @0 | Finite sums use the declared Sets morphism sumOver_S:U(Y)^X⟶U(Y) at the actual additive commutative refinement Y and finite subset point S. Empty sum is zero_Y:1⟶U(Y). | bind.sets.finite_sum at its declared AdditiveCommutativeMonoids parameter. |
| @0 | For finite ordered index family in A, its sum uses the selected associative operation and zero. Natural multiples n·a are the constant-family case. The free additive monoid on S is the finite-word object with additive notation, insertion and unique map extending a supplied family.  | Additive-role free monoid comparison, not a free commutative monoid unless commutativity is imposed. |
| @0 | For finite tables, generated additive submonoids are closures under addition and zero, with actual inclusion; compute additive units (elements with two-sided additive inverse) and their additive group, and solve a+x=b or x+a=b as actual fibres. Homomorphism spaces preserve addition and zero; products/equalizers and congruence quotients retain all maps.  | Monoid constructions under the selected additive role; actual add/zero operations. |

## Version 0

The unital associative additive structure supplies ordered finite sums, including empty zero; unordered finite sums use the commutative refinement.

Concrete additive natural, integer, rational, finite residue and finite-dimensional rational vector parents, as well as the supplied associative finite additive tables with zero. Use op.additive_monoids.add, fun.additive_monoids.underlying and obj.additive_monoids.vectors. Retain actual additive operation and zero; establish the registered nullary zero and actual semigroup/magma projections if needed by the selected domains. Finite sums use the actual identity and additive structure through the declared binder; no product of vectors is inferred.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
