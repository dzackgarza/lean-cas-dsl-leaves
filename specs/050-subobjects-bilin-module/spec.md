# Subobjects of bilinear modules category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.subobjects_bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [fixed B0 formed positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-formed-positives.cas.proposed). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

**@1.** [rx-lift-source-comparison.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-source-comparison.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

**@2.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For C=BilinModule(R,W), a selected mono j:K↪B in C defines (j,Mono j)∈Ob(Subobjects(C)), and a commuting square defines its morphism. Domain:Subobjects(C)⥤C and Inclusion:Subobjects(C)⥤Arr(C) on actual objects and square actions. | Actual formed mono-arrow category; fun.subobjects_bilin_module.domain, fun.subobjects_bilin_module.inclusion, meth.bilin_module.inclusion. Retain underlying module inclusion and actual restricted pairing. |
| @0 | For the selected ordinary-module mono i:K↪Forget(B), the registered lift at the arrow interface supplies the actual formed mono j:B'↪B. This mono is the selected subobject's input, with all its dependent comparison maps. | Lift remains owned by its declared source interface, not a duplicate subobject computation. |
| @1 | Extend the same mono-arrow objects, domain/inclusion functors and square actions to the actual successive change-value and restriction lift outputs. | Same declarations; lift.bilin_module.change_value_restriction and actual composite continuations supply the selected inputs. |
| @1 | For change-value/base-change lifts, compare the actual changed and restricted forms along the selected four-map lift. Saturation or integral submodule membership refers to the actual ℤ-module relation and the pairing pulled back along its public inclusion. Compute that restricted form from the public pairing and inclusion, orthogonal complement and inclusion on the admitted integral finite free domain; a degenerate restriction may be a formed subobject without being an intrinsic lattice.  | Actual restriction/lift coherences, IntegralLattice property classifier. |
| @2 | For fixed formed B=(M,b) and selected module subobjects S,T↪M, lift their inclusions by the actual restriction forms. In the fixed ambient compute meet as module intersection with restricted pairing and join as module sum with restricted pairing; every inclusion preserves the actual restricted form. Equality over B is equality of their images under Forget.  | Actual cartesian restriction along Forget and Subobjects(Mod_R) lattice. |
| @2 | For a formed morphism f:B→C, compute inverse image of a selected subobject T↪C by its module pullback and restriction of b, and image of S↪B by the actual formed image factorization. Give both defining squares, and inclusion maps for their fixed-ambient posets. Orthogonal complement of S is the lift of the corresponding adjoint kernel, retaining actual inclusion; distinguish left and right for nonsymmetric forms.  | FOUNDATIONS §§15,18,28; module subobject and formed-arrow interfaces. |

## Version 0

Modules/Bilinear/Valued/Kernels: actual formed-module subobject with selected inclusion, underlying module subobject and restricted form, fun.subobjects_bilin_module.domain and inclusion. Develop with actual BilinModule and arrow/lift interfaces using ordinary kernel/image foundations. Retain defining maps and witnesses.

## Version 1

Extend the selected formed subobjects to the actual successive change-value and restriction lifts of BilinModule@1. Retain every selected inclusion, ambient, pairing and underlying module map through the full prescribed continuations.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.

## Version 2

The #8 actual restricted forms, including degenerate isotropic lines, invariant sublattice and orthogonal complement, and their induced quotient and comparison maps. Use the underlying module inclusion and the selected form. In isotropic-quotient-v2.cas the perpendicular of ℤe and of 2ℤe is the same submodule of U(2)⊥⟨2⟩, but the actual relation inclusions through it differ. Retain each supplied relation, its mono factor and the fixed-value quotient; no saturation as a side effect of computing the orthogonal kernel.
