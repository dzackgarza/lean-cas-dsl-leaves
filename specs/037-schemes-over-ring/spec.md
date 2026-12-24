# Schemes Over Ring category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.schemes_over_ring`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catschemes_over_ring) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [algebras_schemes.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/algebras_schemes.cas). Required closure: Actual base and coefficient morphism → algebra or affine Spec, including actual placement. [022-commutative-rings](../022-commutative-rings/spec.md) and [023-fields](../023-fields/spec.md).

**@1.** [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec); [affine_varieties.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage), [families.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/families.sage). Required closure: Actual ring quotient/localization and tensor pushout → affine fibre product and base change → maps at the specified points. Differential relation/Jacobian → actual ideal/locus and induced immersion. [022-commutative-rings](../022-commutative-rings/spec.md)@3, [047-ideals-r](../047-ideals-r/spec.md)@1, [025-modules-r](../025-modules-r/spec.md)@2.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R∈Ob(CommutativeRings), the relative polynomial and multivariate polynomial schemes are (Spec(R[x])⟶Spec(R)), (Spec(R[x₀,…,xₙ₋₁])⟶Spec(R)), objects of Over(Spec(R)) via Spec.map of the actual coefficient morphisms. | family.schemes_over_ring, obj.schemes_over.spec_polynomials, obj.schemes_over.spec_mv_polynomials; actual structure map from the chosen coefficient inclusion. |
| @0 | For A=(φ:R⟶A₀)∈Ob(Algebras(R)), relative Spec(A)=Over.mk(Spec.map φ)∈Ob(Over(Spec(R))). An algebra map f:A→B induces the actual arrow relativeSpec(B)⟶_Over(Spec(R))relativeSpec(A) with its commuting triangle over Spec(R). | Actual relative affine construction/action; register a general form only if required by the declared domain. The fixed placements are formal, not new numerical leaf methods. |
| @0 | The relative affine category satisfies the equivalence AffSch_{/Spec R}≃(CAlg_R)^{op}: the formal owner supplies actual functors (relative Spec and relative global sections/opposite algebra), the selected structure arrow of each affine object over Spec R, the action on morphisms, and the unit/counit or equivalent natural comparison data. For A=(φ:R→A₀), relative Spec(A)=Over.mk(Spec.map φ) maps to its structure arrow over Spec R; an R-algebra map f:A→B gives the opposite scheme arrow relativeSpec(B)→relativeSpec(A) with its commuting triangle. The equivalence is an actual comparison, not an unqualified identification; if a formal model chooses a strict opposite-category presentation, state that model and prove its comparison (including structure arrows and maps) with the geometric relative affine category. | Actual relative affine equivalence and structure-arrow functor (Schemes, Algebras); preserve both functors and comparison data needed by later constructions. |
| @1 | For the selected relative affine presentation and base-ring map use the actual base-change object, structure maps and cartesian square; compute section/fibre only on supplied maps. | #9 families.sage; selected affine algebra pushout. |
| @1 | For the selected relative affine objects, point fibres use actual residue-field maps and tensor pushout; a section has the actual map over Spec R, not a point value detached from the family. | #9 families.sage, original affine_varieties.sage; actual relative Spec and base-change maps. |

## Version 0

The selected scheme over Spec(R) from an actual R-algebra of the preceding version. Use family.schemes_over_ring and obj.schemes_over.spec_polynomials/spec_mv_polynomials (Algebra/Schemes). Retain the selected map to Spec(R) induced by the actual coefficient map, not just the underlying scheme. These placements are formal unless a declared computation is demanded.

## Version 1

In the affine subcategory over Spec R, transport the actual algebra structure arrows, not just the selected coordinate algebra or base label. An arrow over Spec R must satisfy its commuting triangle; the carrier identity between distinct structure maps is invalid. Base change along Spec(q):Spec S→Spec R is covariant on scheme arrows, using the contravariant Spec of the corresponding algebra pushout maps: for f:A→B over R, S⊗f:S⊗A→S⊗B induces Spec(S⊗B)→Spec(S⊗A), compatible with both selected projections. The generic slice adjunction is postcomposition left adjoint to pullback, not a new geometry-specific adjunction. Execute the kernel’s affine-fibre-maps-v1.cas (distinct structure maps, nonreduced fibre, two distinct mediators, induced endomorphism) and reject noncommuting-affine-triangle.cas. For a fibre over a supplied prime use its actual residue-field arrow and retain the resulting scheme, even when nonreduced.

Relative affine presentations over the admitted exact rings, including base change, sections given by compatible algebra maps, fibres over supplied points, relative products and the actual open/closed comparisons. No general point search is required on arbitrary schemes.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
