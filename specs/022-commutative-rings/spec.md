# Commutative Rings category implementation

Category: `cat.commutative_rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Integers, rationals and finite residue rings with actual commutative structure, integer coefficient maps and forgetful actions. NamedCommutativeRings: obj.commutative_rings.integers/integers_mod/rationals, mor.commutative_rings.integer_coefficients; fun.commutative_rings.ring and multiplicative_commutative_monoid. Co-develop Rings@0 and the selected commutative monoids. Preserve the chosen quotient morphism.

## Version 1

Univariate polynomial algebras over the admitted exact Z/Q and residue coefficients, with actual constants/variable maps and selected changes of coefficients. Polynomials and PolynomialPresentations supply the declarations; their Sets-owned factorization and root maps retain admitted nonzero/monic hypotheses and complete outputs. Square matrix rings are not included as commutative parents.

## Version 2

The actual real and complex commutative rings at their supported exact algebraic point domains and their selected polynomial rings, including multivariate polynomial rings with their variable and coefficient maps. Use NamedCommutativeRings' rational_real_coefficients, rational_complex_coefficients and real_complex_coefficients. Co-develop Rings@2 and Fields@2; preserve exact coefficients and induced maps into the chosen extension field. Extend to the formal power-series commutative ring/quotient parents of Rings@3 as required.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
