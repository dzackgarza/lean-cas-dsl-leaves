# Rings category implementation

Category: `cat.rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**exact scalar rings.**

Integers, rationals and ZMod(n), n > 0 (the actual ZMod(0) integer case where selected). Use obj.rings.integers/integers_mod/rationals, num.rings, op.rings.add/mul/pow/neg and the actual inherited operation derivations. Co-develop the relevant additive and multiplicative interfaces, semirings, and the selected ring carrier cells in NamedRings, ComputationDerivations, MonoidOperationAgreement and AdditiveOperations. Implement actual ring homomorphism actions, including the integer coefficient quotient. Retain the scalar parent and selected zero/unit; division belongs to its admitted units/field reading.

## Version 1

**finite algebraic parents.**

Integer/rational univariate polynomial rings and the required finite residue-coefficient polynomial rings; square matrices of arbitrary admitted finite size over rationals and residue rings. Use obj.rings.polynomials, obj.rings.matrices and the actual coefficient and variable maps. Return actual parent, polynomial coefficients, matrix dimensions and entries. The selected matrix ring need not be commutative. Co-develop the exact Sets morphisms and ordinary module linear-map interfaces. Include all prior required polynomial/matrix constructions as their stated coefficient domains extend.

## Version 2

**exact algebraic real/complex coefficient domains.**

Extend the ring interface to the actual real/complex objects in NumberSystems with supported exact algebraic point representations (not a claim to implement all real or complex values), polynomials with exact algebraic coefficients, and required multivariate polynomial parents. Preserve selected coefficient inclusions and their actual induced maps. Co-develop the corresponding CommutativeRings/Fields and Sets arithmetic/root/comprehension domains. Analytic expressions are separate admitted symbolic representations, not arbitrary precision floating replacements for exact algebraic values.

## Version 3

**formal series and quotients.**

The actual registered power-series rings over the selected integer, rational and real coefficient domains (Algebra/Calculus, Series and SuccessorSeries), with exact lazy coefficients, variable/constant maps and ring operations at the admitted representations. Establish the actual quotient by the ideal (t^n), its projection and the coefficientwise induced map along the admitted inclusions. Use the selected demanded coefficient and truncation interfaces of Sets@6, retaining the whole series and actual quotient value. Construction does not enumerate an infinite coefficient family.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
