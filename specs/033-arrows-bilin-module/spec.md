# Arrows Bilin Module category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.arrows_bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catarrows_bilin_module) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [fixed B0 formed positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-formed-positives.cas.proposed). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

**@1.** [rx-lift-source-comparison.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-source-comparison.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

**@2.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:B⟶_BilinModule(R,W)C, Arrow.mk f is an object of Arr(BilinModule(R,W)); a morphism is the actual square (a,b) with g∘a=b∘f. | Actual Arrow category; preserve both actual formed endpoints and maps. |
| @0 | Arr(Forget):Arr(BilinModule(R,W))⥤Arr(Mod_R) and Arr(FixedValue):Arr(BilinModule(R,W))⥤Arr(BilWForm(R)) with actual arrow and square actions. | Constructor action ctor.arrow on fun.bilin_module.forget and fun.bilin_module.fixed_value, not independent recomputed maps. |
| @0 | For the selected forget functor U:C⥤D, B∈Ob(C) and mono i:K↪U(B) in D, the declared lift computation yields B'∈Ob(C), j:B'⟶_C B, s:U(B')⟶_D K and t:K⟶_D U(B'), with inverse equations and U(j)=i∘s. For Y∈Ob(C), g:U(Y)⟶K, f:Y⟶B, U(f)=i∘g, return h:Y⟶_C B' satisfying s∘U(h)=g and j∘h=f. Use the actual selected lift. | lift.bilin_module.restrict on ctor.arrow(fun.bilin_module.forget), with its actual MonoLiftComputation/MonoLiftFactorComputation, with all four callable components and actual factor. Keep monicity and universality as formal evidence/laws. |
| @0 | For an ordinary map f:U(B)→N, with B fixed-value formed, lift its kernel inclusion to B by restricting the original pairing. In general the restricted form is not zero; for a form-preserving f to another formed object the restricted pairing on its kernel vanishes. Retain the actual ordinary map and inclusion. | RX08; ModuleKernelRestriction.ordinaryKernelRestriction/ordinaryKernelInclusion. |
| @0 | For admitted fixed-value formed maps over fields, the actual image factorization in carriers carries the restricted target form; the relation kernel is contained in both source radicals because the map preserves the pairing. The coimage quotient therefore has the descended source form and its canonical comparison with the image is a formed isomorphism. For parallel fixed-value arrows f,g the quotient of the common target by im(U(f)-U(g)) exists only with both radical containments as in BilinModule@0; carry the actual formed projection and universal factors, not a variable-value cokernel. | Ordinary fixed-value form image and quotient comparison using Arrows(Modules)@0 and Quotients(Modules)@0. Use the generic diagram factor of BilinModule@0; no second descent operation. |
| @1 | Arr(ChangeValue_α):Arr(BilinModule(R,W))⥤Arr(BilinModule(R,W')); Arr(BaseChange_q):Arr(BilinModule(R,W))⥤Arr(BilinModule(S,S⊗_R W)), on actual arrows and commutative squares. | Constructor action on fun.bilin_module.change_value/base_change with their actual parameters; reuse actual lift/mediator arrows. |
| @1 | Extend the same arrow objects, square and functor actions to full composed lifts and integral carrier/value domains. | Same mathematical arrow structure; selected lift computations remain at their declared owners. |
| @1 | For the selected F=ChangeValue_α:C⥤D, B∈Ob(C), mono i:K↪F(B), return B'∈Ob(C), j:B'⟶_C B, s:F(B')⟶_D K, t:K⟶_D F(B'), with inverse equations and F(j)=i∘s. On actual compatible f:Y⟶B and g:F(Y)⟶K, return h:Y⟶_C B' satisfying j∘h=f, s∘F(h)=g. | lift.bilin_module.change_value_restriction on ctor.arrow(fun.bilin_module.change_value); F=changeValue(α), keep the actual selected input i and all four results, not only an isomorphic carrier. |
| @1 | For U:C⥤D and V:D⥤E with the selected lift data, lift i:K↪V(U(X)) along V at U(X), obtaining Y∈Ob(D), j:Y⟶U(X), s:V(Y)⟶K and inverse t. Lift the admitted mono j along U at X, obtaining X′∈Ob(C), k:X′⟶X, a:U(X′)⟶Y and inverse b. The composite defining arrow is k, the comparison is s∘V(a):V(U(X′))⟶K with inverse V(b)∘t. Retain both stages. On a compatible f:Z⟶X and g:V(U(Z))⟶K, factor U(f) along the selected V-lift and then factor f along the selected U-lift using the first factor as the base arrow. | Compose the registered MonoLift computations and factor operations according to their typed declarations. A generic composition, not a second category-specific operation with a fabricated ID. Extend fixed-value/forget/restriction and their actions to admitted integral carriers. |
| @1 | For change of value α and extension of scalars q, compute the transformed arrow and the actual comparison from its underlying module diagram; lifted kernels/images use the actual newly selected data, and composite lift mediators satisfy both comparison and defining-map equations. Admit only the stated mathematical lift domains (e.g. forget and change value over fixed carrier), not a lift along every functor. | Actual lift classifiers and their composition laws (FOUNDATIONS §§31,57). |
| @2 | Extend the same actual formed image, underlying kernel restriction and descended quotient maps to the integral formed domains of BilinModule@2, with the original isotropic-reduction and sublattice continuations. | BilinModule@2 and actual integral module/quotient comparisons. |

## Version 0

Actual arrows between the selected rational formed modules and commutative squares preserving their pairing compatibility. Use the registered arrow constructor and its action along fun.bilin_module.forget and fixed_value. Retain actual carrier maps, fixed value module and endpoints, and the induced square for ordinary-kernel restriction. Execute the fixed-value quotient and rejection controls of BilinModule@0 with the actual selected kernel/quotient comparison and mediator.

## Version 1

Actual arrow actions for BilinModule@1 change-value/base-change and full composed lifts, with all dependent maps, inverses and compatibility from the previous stage. Use the declared arrow functor actions and the actual selected factorization maps. The full source-comparison and prescribed-stage continuations exercise the same retained maps.

## Version 2

The #8 formed restriction, quotient/orthogonal maps and their actual comparison/lift data, including degenerate subobjects used in cusp reductions. In [isotropic-quotient-v2.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/isotropic-quotient-v2.cas), retain the factor of the given relation through the actual orthogonal inclusion, the fixed-value projection and the compatible-map descent. The two selected quotients need not be isomorphic even when their perpendiculars are.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
