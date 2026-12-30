# Schemes category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.schemes`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

**@0.** [algebras_schemes.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/algebras_schemes.cas). Required closure: Actual base and coefficient morphism → algebra or affine Spec, including actual placement. [022-commutative-rings](../022-commutative-rings/spec.md) and [023-fields](../023-fields/spec.md).

**@1.** [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec); [affine_varieties.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage), [families.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/families.sage). Required closure: Actual ring quotient/localization and tensor pushout → affine fibre product and base change → maps at the specified points. Differential relation/Jacobian → actual ideal/locus and induced immersion. [022-commutative-rings](../022-commutative-rings/spec.md)@3, [047-ideals-r](../047-ideals-r/spec.md)@1, [025-modules-r](../025-modules-r/spec.md)@2.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Spec(R)∈Ob(Schemes) for R∈Ob(CommutativeRings); for φ:R⟶_CommRing S, Spec.map(φ):Spec(S)⟶_Schemes Spec(R), the action of the actual contravariant Spec functor. Use formal interpretation for the selected affine placements. | obj.schemes.spec_base and actual Mathlib Spec functor. Expose the map action where demanded; formal placement uses Lean, with no fabricated leaf call. |
| @0 | On affine presentations use the actual Spec/Γ comparison, contravariant map action and the selected closed points only where a map is supplied. | algebras_schemes.cas; actual Spec formal comparison. |
| @1 | For the selected finite-presentation affine subschemes use the defining ideal, closed immersion, principal opens from localization, membership at a specified point, and actual coordinate-ring quotient/localization maps. For the specified characteristic-zero smooth ambient affine equations, compute the singular locus via the actual Jacobian/Fitting ideal construction under its verified dimension/complete-intersection hypotheses; preserve the scheme structure. A Fitting fibre-dimension threshold alone is not a general smoothness criterion: use the stated geometric hypotheses and distinguish the actual differential module, its fibre dimensions and the locally free locus (Core(Mod_R)@2). | #9 affine_varieties.sage, singular_curves.sage, blowups.sage; Algebras@1, Ideals@1, CommutativeRings@3. |
| @1 | For supplied affine maps compute the actual classical fibre product by the tensor pushout, with projection/mediator; retain the derived comparison when requested. Base change and dimension use the actual coordinate algebra and map. | #9 families.sage, affine_varieties.sage; Algebras@1 and SchemesOverRing@1. |

## Version 0

The declared affine Spec constructions of the selected polynomial/commutative ring parents, with actual contravariant morphism action where selected. Use Algebra/Schemes and obj.schemes.spec_base; retain the selected coordinate ring and map. The existing affine scheme typing judgments are formal. Expose native affine computations only for actual declared computational obligations, not an ad hoc scheme representation for formally settled questions.

## Version 1

Finite affine presentations with specified exact coefficient rings, finitely generated ideals, and finitely many localization denominators. Closed/basic open immersions, fibre products, dimension and actual residue maps at supplied primes use the corresponding commutative-ring operations. A principal open on a presented quotient is Spec(R[1/a]) with the contravariant localization arrow, not the reduced open locus or a fraction field. The empty open for nilpotent a has zero coordinate ring. The induced stalk map of a scheme arrow is the localization factor on the actual contracted prime and selected source/target local rings (CommutativeRings@3). For rational points require a supplied compatible ring morphism, not an algorithm deciding rational-point existence for arbitrary varieties. Distinguish a prime of A (a point of the underlying topological space), a K-valued point Spec K→Spec A given by A→K, and a categorical point Spec ℤ→Spec A. The residue-field point at a supplied prime is the actual A→κ(p), not an arbitrary rational point. For Spec(f) induced by f:A→B, the underlying point map is contraction of primes, not extension. Preserve nilpotents in classical fibre products: the selected pushout at Algebras@1 yields the scheme structure, including its actual projections and pullback factor. The relative control affine-fibre-maps-v1.cas is specified at the kernel owner; no point enumeration or separately reconstructed reduced locus is a substitute.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
