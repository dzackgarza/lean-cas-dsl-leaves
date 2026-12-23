# Subobjects Modules R category implementation

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsubobjects_modules_r) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas), [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas). Required closure: Actual inclusion, ambient, generated subobject, membership and relation maps. [025-modules-r](../025-modules-r/spec.md)@0, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [029-core-subobjects-modules-r](../029-core-subobjects-modules-r/spec.md).

**@1.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual inclusion, ambient, generated subobject, membership and relation maps. [025-modules-r](../025-modules-r/spec.md)@1, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [029-core-subobjects-modules-r](../029-core-subobjects-modules-r/spec.md).

**@2.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Actual inclusion, ambient, generated subobject, membership and relation maps. [025-modules-r](../025-modules-r/spec.md)@2, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [029-core-subobjects-modules-r](../029-core-subobjects-modules-r/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For field K and n∈ℕ, S:1⟶𝒫(U(V_n(K))), the submodule span(K,S) yields the mono-arrow span_K(S)↪V_n(K) as an object of Subobjects(Mod_K). More generally an admitted i:L↪M in Mod_R is a subobject; its maps are commuting squares of such monos. | obj.subobjects_modules.span at its declared field/coordinate domain; actual mono-arrow subobject construction. |
| @0 | Domain:Subobjects(Mod_R)⥤Mod_R, Inclusion:Subobjects(Mod_R)⥤Arr(Mod_R), Forget:Subobjects(Mod_R)⥤Subobjects(Sets), including their actual square actions. | fun.subobjects_modules.domain, fun.subobjects_modules.inclusion, fun.subobjects_modules.forget; meth.submodule_domain and meth.submodule_inclusion. |
| @0 | Rank of a selected subobject i:S↪M is the cardinal-valued composite Core(Subobjects(Mod_R))→Core(Mod_R)→Cardinals on its actual domain S. For a vector space this agrees with cardinal dimension; the finite natural observation needs finite-cardinal admission. Distinguish residue-fibre dimension and local freeness, e.g. rank_ℤ(ℤ/2)=0 while dim_𝔽₂((ℤ/2)⊗𝔽₂)=1. Preserve historical meth.subobject_dim only at its formally declared domain/codomain and explicit comparison. Membership and set_eq use the actual underlying mono and predicate functors. For S,T with a common actual ambient, extensional equality compares the images of their inclusions, not chosen bases or selected representative identity. | meth.subobject_dim, fun.subobjects_modules.rank (Core-owned); actual ambient equality predicate; register selected module subobject equality if not already admitted. **Original source demand:** `meth.subobject_dim`: [reconstructed_extensions_20261024.complete.rx08.kernel_dimension](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx08-ordinary-kernel.cas#L19). |
| @0 | For fixed M selected monos into M form a thin category (factors are unique by monicity); its isomorphism classes form the inclusion poset. Retain actual representatives and over-M comparison arrows (id_ℤ and −id_ℤ are distinct monos but isomorphic over ℤ). Compute sum as image of S⊕T→M and intersection as pullback S×_M T, with actual comparison maps and inclusions in M. Bottom and top are 0↪M and id_M; finite families use sums/intersections and their universal factors. Class-level extent equality is not representative equality; canonical Submodule models require their selected correspondence with the mono interface. | Actual Submodule lattice, biproduct/image and pullback. |
| @0 | For f:M→N, inverse image of T↪N is pullback, direct image of S↪M is im(f∘i_S); give actual squares/factorization and the adjunction on fixed-ambient submodule posets. For S⊆T⊆M return the unique inclusion S→T, and quotient T/S with the actual projection and induced mono into M/S. | Mathlib Submodule.map/comap, quotient and third-isomorphism comparison; actual linear maps. |
| @0 | For a finite family a:S→U(M), span is im(F_R(S)→M) with free cover and inclusion. For y∈M decide membership via factorization through that inclusion; select coefficients in the fibre of the free cover when asked. Choose a generating cover or (on admitted free domains) a basis framing, retain both maps of any coordinate iso. Linear independence is injectivity of the free extension, spanning is epimorphy, basis iff both. | FOUNDATIONS §§13,73–74; FreeCover/BasedModule comparison and actual span membership. |
| @1 | Extend mono-arrow objects, span and equality where admitted to the actual polynomial constants and integral submodules and retain the selected inclusions and map actions. | Same mathematical signatures, actual integer relation/inclusion data. Use the separately admitted polynomial/integral presentations, not rationalization. |
| @1 | Extend sum/intersection, map/comap, inclusion, generating covers and quotients to exact integral module presentations. Over ℤ, saturation of S in a finite free M is {m:∃r≠0,rm∈S} with actual inclusion and quotient; compute it via fraction-field span intersected with M. Primitive iff M/S torsion-free. Preserve integral submodules rather than comparing only rational spans. | FOUNDATIONS §28.1, §§73–78; PID submodule and saturation constructions. |
| @1 | For a selected free splitting of the torsion-free quotient, retain the actual section, projection and comparison of the biproduct decomposition; a free part as an embedded submodule is chosen, not canonical. For a supplied subspace complement retain its actual splitting data. | #7 corrected mixed integral module examples; FreeCover/Coord actual maps. |
| @2 | Extend generated submodule, sum/intersection, map/comap, quotient relations and selected solution/cover operations to the admitted polynomial coefficient presentations of Modules@2. Retain the actual kernel and inclusion, including the coefficient cover. | Same intrinsic module subobject construction; polynomial relation operations of Modules@2. |

## Version 0

Finite-dimensional rational subspaces as actual submodules with their inclusion into the selected ambient module; spans of arbitrary finite families, exact kernel/image from actual linear maps and selected maps between subobjects. Use obj.subobjects_modules.span, fun.subobjects_modules.inclusion/domain/forget, and the actual kernel/image inclusion and factorization maps. Compare subobjects in their actual ambient (basis change need not change the subobject). Use exact subspace membership, rank through Core(Subobjects) and the selected carrier/subset action; retain actual defining maps.

## Version 1

All selected finite integral presentations and their submodule, torsion, invariant and coinvariant relation constructions with actual inclusions; include sum/intersection, map/comap, saturation in finite free ℤ-modules, membership/lifts, and chosen splitting comparisons. The ℚ-linear constants submodule is admitted with the polynomial-module domain of Modules@1. Compare actual integral submodules, not their rational spans.

## Version 2

Extend to the actual selected polynomial-coefficient presentation submodules and their relation and cover maps, and retain the later #7/#8/#9 continuations at the declared domains. The ordinary finite integral submodule calculus and selected splitting belong to @1.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
