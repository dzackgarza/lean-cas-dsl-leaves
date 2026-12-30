# Quotients of fixed-ring modules category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.quotients_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [linear-algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/linear-algebra.cas), [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas). Required closure: Actual relation submodule and quotient projection/mediator; [025-modules-r](../025-modules-r/spec.md)@0, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md).

**@1.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual relation submodule and quotient projection/mediator; [025-modules-r](../025-modules-r/spec.md)@1, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md).

**@2.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Actual relation submodule and quotient projection/mediator; [025-modules-r](../025-modules-r/spec.md)@2, [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For p:M↠Q an actual epi in Mod_R, the quotient object is (p,Epi p)∈Ob(Quotients(Mod_R)), the full subcategory of Arr(Mod_R) on epis. Projection:Quotients(Mod_R)⥤Arr(Mod_R) and Codomain:Quotients(Mod_R)⥤Mod_R send p to its actual arrow and Q; maps to the actual square and its codomain component. | Actual quotient category in Modules/Operations; fun.quotients_modules.projection, fun.quotients_modules.codomain, meth.quotient_projection, meth.quotient_codomain. |
| @0 | For selected epi p:M↠Q and g:M⟶_Mod_R N killing its actual relation kernel, the unique desc:Q⟶_Mod_R N with desc∘p=g. Return that linear map with actual endpoints (existence/uniqueness from the module quotient's universal property). | Use actual selected quotient/epi universal-property declaration at formal owner; if needed expose the mediator, not a guessed lift based on quotient dimension. |
| @0 | For fixed M, quotient points p:M↠Q correspond to relation submodules ker p↪M with actual comparison M/ker p≅Q. For relation submodule S↪M the inverse construction is cokernel M↠M/S; both comparisons retain p and the projection. Over id_M a quotient arrow Q→Q′ exists precisely when ker p⊆ker p′, and is unique by epimorphy. | Actual coimage/image and quotient universal property in Mod_R, not an equality of representatives. |
| @0 | For a compatible square (a,b) with a:M→M′ and a(S)⊆T, descend a to M/S→M′/T by [m]↦[a(m)], retaining the actual commutative square. For S⊆T⊆M, the successive quotient comparison (M/S)/(T/S)≅M/T retains both projections and its inverse. For a supplied point of M/S choose a representative of its actual projection fibre and return its coset of S. | Actual Submodule quotient and map; selected representative fibre. |
| @0 | For a selected subquotient of M retain i:S↪M and q:S↠Q with its actual relation kernel. Compatible ambient/submodule maps carrying relations into relations descend to Q; keep all defining squares. | Subobjects(Mod_R), Quotients(Mod_R), actual submodule and quotient descent. |
| @0 | For an admitted module quotient q:M↠Q and actual points m,m′:1→M, q(m)=q(m′) in Q iff m−m′∈ker q as the actual submodule/relation; the implication uses linearity and the definition of the kernel. Keep distinct equality on Q, membership of a point m in the actual relation submodule ker q↪M, admission/construction of a point of Q, membership of a supplied point of Q in a specified subset of Q, and choice of a representative in a selected projection fibre q^{-1}(y). Specify only the actual independently demanded predicates and lifts with their exact inputs and returned maps; do not introduce an unspecified primitive called quotient membership. | Actual module quotient/map, kernel submodule membership, point equality and selected projection-fibre lift; no quotient-membership port. |
| @1 | Extend quotient objects, projections/codomain actions and mediators to exact finite integral presentations and the selected ℚ-linear polynomial module, retaining actual relation and quotient map. | Same declared quotient operations; ordinary module coimage/cokernel computations are Arrows(Modules)-owned. |
| @1 | For exact integral presentations and the selected ℚ-linear polynomial module, use actual relation maps and Smith/normal-form presentations (where their hypotheses hold). Compute induced quotient homs by descent, equality of quotient points via difference in the actual relation submodule, and actual isomorphism of repeated quotient presentations. For finite integral quotients compute underlying cardinal, annihilator and invariant factors in their actual categories. | FOUNDATIONS §§73–78, actual presentation and core invariants. |
| @1 | For the selected torsion-free quotient of a finitely generated integral module, choose a basis of its free quotient and lift that basis along p; the lift is a section. Retain the resulting comparison with the direct sum of the torsion submodule and the free quotient. The section, unlike the quotient, is chosen.  | Actual basis/free-cover and split short exact sequence; not a natural choice of representatives. |
| @2 | Extend all ordinary quotient and induced map/representative-fibre operations to the admitted exact polynomial coefficient presentations of Modules@2. For the selected later homological consumers preserve the actual quotient of cycles by boundaries and the induced maps. | Modules@2, Arrows(Mod_R) and Ch(Mod_R); native relation maps and quotient universal property. |

## Version 0

Modules/Operations: quotient category; fun.arrows_modules.cokernel, fun.arrows_modules.coimage, fun.quotients_modules.projection and codomain. Start with finite-dimensional rational modules and the named integer residue quotients ℤ↠ℤ/n, including n=1, with the actual rank-one cover and its mediator for a supplied generator (see [CyclicModules@0](../085-cyclic-modules/spec.md)); co-develop with module arrows/subobjects. Retain actual projection, source, codomain and induced maps.

## Version 1

All selected finitely presented integral modules, including mixed free/torsion quotients and invariant/coinvariant projections, actual relation data, representatives and selected free sections of torsion-free quotients. Use actual quotient and descent, not a reconstructed finite group or arbitrary splitting. Retain the selected polynomial module quotient when its ℚ-linear maps are admitted.

## Version 2

Extend the ordinary quotient, relation and induced-map calculus to the admitted polynomial-coefficient presentations and later #7–#9 continuations. The mixed integral module and its ordinary torsion-free quotient, chosen splitting and coinvariant projection are already @1. The specified derived observations use their actual complexes.
