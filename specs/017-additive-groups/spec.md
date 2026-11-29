# Additive Groups category implementation

Category: `cat.additive_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), a:X×X⟶X, z:1⟶X, neg:X⟶X satisfying additive group laws, construct the AddGrpCat object. Actual arrows preserve addition and zero. | Actual AddGrpCat; required finite-table and homomorphism constructor exposure. |
| @0 | For A∈Ob(AdditiveGroups), neg_A:U(A)⟶U(A); the functors AdditiveGroups⥤AdditiveMonoids and AdditiveGroups⥤Groups (multiplicative wrapper of the selected additive structure), with their actual object/map actions. | Required selected negation exposure; fun.additive_groups.additive_monoid, fun.additive_groups.to_groups; inverse uses actual group presentation if so derived. |
| @0 | The registered natural isomorphism of the two selected carrier functors on AdditiveGroups: each component is an isomorphism of Sets objects with its actual two arrows, natural in the actual group maps. | cell.additive_groups.carrier. Compare the carriers, not ring addition with multiplication. |
| @0 | For additive group A and a∈U(A), integer multiple map ℤ→A, n↦n·a, with actual inverse and addition; cyclic subgroup is its image, order its cardinal. For finite additive tables use the Groups@0 generated subgroup, hom, kernel, image, normal quotient and action interfaces through the actual additive-to-multiplicative comparison.  | Group role equivalence and declared carrier comparison. |
| @0 | For commutative additive groups use the actual equivalence Ab≃Mod_ℤ (unique integer action). Free abelian group on S is ℤ^(S), relation quotients and maps from selected generators are the corresponding ℤ-module constructions. Torsion, annihilator and rank use the actual ℤ-module and ideal/cardinal outputs, not additive-group-size proxies. Initially finite abelian groups, ℤ^n and the selected finite-rank rational additive groups for arithmetic and supplied maps; finitely presented abelian invariant factors use Modules@1.  | FOUNDATIONS §90 and Addendum Free Objects §8.2; actual commutativity refinement, not every additive group is abelian. |

## Version 0

The additive groups of integers, rationals, finite residue and rational vector spaces with actual inverse and additive maps. Use fun.additive_groups.additive_monoid and fun.additive_groups.to_groups, with cell.additive_groups.carrier (Algebra/AdditiveOperations) and the actual admitted operation agreement. The explicit presentation as a multiplicatively written group may carry addition as its product; its actual map action must be retained. A ring's multiplication and addition remain different selected operations, even where the carrier comparison is an identity. Resolve the ambiguity with the declared operation bindings/comparisons or explicit selection, not an engine convention.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
