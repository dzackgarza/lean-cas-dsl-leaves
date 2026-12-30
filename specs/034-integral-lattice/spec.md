# Integral Lattice category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.integral_lattice`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catintegral_lattice) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Actual A_n, E8, integral lattice object and form → rank; [031-bil-wform](../031-bil-wform/spec.md) and [030-core-modules-r](../030-core-modules-r/spec.md).

**@1.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [fixed B0 formed positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-formed-positives.cas.proposed). Required closure: Actual integral adjoint→dual inclusion→cokernel and quotient map→cardinal, with source and target preserved; [031-bil-wform](../031-bil-wform/spec.md)@1, [025-modules-r](../025-modules-r/spec.md)@1, [048-quotients-modules-r](../048-quotients-modules-r/spec.md)@1.

**@2.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec); [user-authored lattice transcript](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage). Required closure: Actual sublattice inclusions, discriminant forms and induced hom → isotropic subgroups, overlattice and glue; actual definite/indefinite isometry, subgroup, orbit and cusp maps. [025-modules-r](../025-modules-r/spec.md)@1 (ordinary integral maps and subquotients), [032-bilin-module](../032-bilin-module/spec.md)@2, [013-groups](../013-groups/spec.md)@1, [039-arrows-groups](../039-arrows-groups/spec.md)@1, [040-subobjects-groups](../040-subobjects-groups/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | E8∈Ob(IntegralLattice(ℤ)) with its actual specified form and carrier; a selected admitted integral lattice is an object of IntegralLattice(R) with the formal lattice structure/evidence. ForgetForm:IntegralLattice(R)⥤BilinModule(R,R), with actual map action. | obj.integral_lattice.e8, fam.integral_lattice, fun.integral_lattice.forget_form; expose actual IntegralLattice constructor when required. Existing rootA constructors in BilWForm do not become IntegralLattice ports by spelling. **Original source demand:** `fun.integral_lattice.forget_form`: [lattices.rank.e8](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L6); `obj.integral_lattice.e8`: [lattices.rank.e8](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L6). |
| @0 | Rank and cardinality use the declared core functors after actual carrier selection, with outputs in Cardinals. Pairing is the Sets morphism U(M)×U(M)⟶U(W) for the selected lattice form, with its actual value module W. | Existing rank/cardinality and pairing declarations at their respective owners; no duplicated lattice rank operation. |
| @0 | For the selected A_n and E8 lattice objects retain the actual carrier, form and selected Gram presentation, the rank invariant and its finite-cardinal comparison. A basis comparison transforms G by PᵀGP. | lattices.cas and B0 lattices.rank.e8; actual named construction and coordinate comparison. |
| @1 | Use actual BilWForm(R) metric dual/discriminant objects and their defining formed morphisms from the integral-form object, as specified by BilWForm@1. Extend the selected lattice/form maps and quotient continuations without losing the actual scalar/value/ambient data. | BilWForm@1 operations with actual selected L and defining maps. Integer elementary divisors/invariants computed via their admitted quotient/group interfaces. Do not identify lattice with an arbitrary same-rank form. |
| @1 | For the selected arithmetic domain R=ℤ, K=ℚ, V=L⊗K with actual map L↪V. Metric dual L#={x∈V:b_K(x,L)⊆ℤ} with inclusion, and the comparison L#≅Hom_Z(L,ℤ), x↦b_K(x,-). Discriminant A_L=L#/L, with quotient map and actual comparison to coker(adj_b). Discriminant bilinear pairing ([x],[y])↦b_K(x,y) mod ℤ in ℚ/ℤ; for even L, quadratic value b_K(x,x) mod 2ℤ in ℚ/2ℤ (or explicitly compared half-value convention). Return actual value quotient maps and form. Its cardinality is abs det G for a chosen integral basis, as a cardinal object; invariant factors use the actual Smith quotient iso.  | FOUNDATIONS §§24–26, Nikulin 1980; actual metric dual/defect comparison and selected quadratic convention. |
| @2 | Orthogonal sum and scaling by nonzero integer on the admitted domain; construct the actual form-preserving inclusions for sum and the changed pairing for scaling (identity of carriers is not in general an isometry). Include standard rank-one and hyperbolic plane objects and A,D,E root lattices with actual root presentations, sign convention and Gram comparison.  | Lattices/Valued/Standard and FOUNDATIONS §§21–23,68–72. |
| @2 | For a supplied isometric embedding i:L↪M compute primitivity via torsion-free cokernel, orthogonal complement ker(M→Hom_Z(L,ℤ)), and actual inclusions; compare sum of L and L⊥ to M using the actual embedding and quotient. For a supplied lattice isometry, act on metric dual and discriminant form, including inverse maps; compute the actual induced finite automorphism and kernel of the discriminant representation on the admitted finite definite automorphism groups.  | FOUNDATIONS §§26–28; actual orthogonal and quotient maps. |
| @2 | For even L with nondegenerate rational extension, isotropic subgroups H↪A_L are subgroup points on which the discriminant quadratic map vanishes. Pull back L#↠A_L along H↪A_L to obtain the actual overlattice L_H↪L# with restricted pairing, L↪L_H and L_H/L≅H. Its discriminant form is H^⊥/H, with comparison induced by inclusions and quotient maps. For an anti-isometry of selected discriminant subgroups of even L and M, form its graph in A_L⊕A_M and apply the same isotropic pullback to L⊕M. Require vanishing of the quadratic map on H, not merely the bilinear self-pairing modulo ℤ. An integral (possibly odd) overlattice obtained from bilinear-isotropic data is not the even refinement. The quotient comparison uses L_H#=π⁻¹(H^⊥) in L#, where π:L#→A_L, then descends π along L_H to H^⊥/H; do not compare only cardinalities. | FOUNDATIONS §§25–28; Nikulin 1980 Proposition 1.4.1, actual Lattices/Valued/Overlattice and Gluing constructions. |
| @2 | For a selected primitive totally isotropic P↪L with L finite free symmetric and nondegenerate, refine the actual BilinModule@2 fixed-value quotient P^⊥/P to an integral lattice. Retain the orthogonal inclusion, factor P→P^⊥, quotient projection to the forgotten lattice form and its universal factors. A primitive vector may have divisibility greater than one. For supplied integral isometries and primitive embeddings, retain the actual matrix/linear map and inverse or defining inclusion, preserve the form, and compute the induced discriminant action. Decide and construct isometries on the exact source-prescribed definite and supported indefinite domains; full O(L), the component-preserving subgroup O⁺(L) and discriminant kernel are separate selected groups. | Research #8, actual IsotropicReductionData and EvenReduction, U(3) example, Dawes/Sterk and the original lattice specs; use existing indefinite-isometry port and actual discriminant hom. |
| @2 | For selected lattice norm/root and invariant-submodule requests retain the actual subset or generated submodule and inclusion; use the specified norm-shell enumeration on definite domains and the admitted orbit methods on indefinite domains. For the supplied swap involution compute fixed/anti-fixed submodules and the index/quotient of their sum. | Research #8 and coxeter.sage root, reflection and invariant_coinvariant_sublattice_pair; actual module actions. |

## Version 0

The selected A_n integral lattice objects (the existing named A_n construction is registered at BilWForm; expose the corresponding integral-lattice object if needed) and registered E8 integral lattice objects on their selected free integer modules and Gram/form data, including rank, actual form and underlying module maps. Use fam.integral_lattice, fun.integral_lattice.forget_form, the actual integral lattice constructors and their selected comparisons. Co-develop BilWForm/BilinModule and ordinary integer module interfaces. Return actual lattice values and maps, not rank alone.

## Version 1

The selected dual/discriminant and quotient continuations through BilWForm@1 and actual formed-module/lattice comparisons. Preserve the supplied form, defining inclusion, ambient and quotient map; compute exact integer elementary divisors and invariants on the actual input. The further finite discriminant and gluing domain is Version 2.
The selected negative A₂ control in [formed-cokernel-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/formed-cokernel-v1.cas)
uses its actual dual element G⁻¹e₁, quotient projection, value map and
pairing. The nonzero value -2/3 mod ℤ differs from +2/3 mod ℤ.

## Version 2

**Research consumers, after the baseline.** Recover #8, using the original lattice spec and numbered fixtures, not a finite-definite-only surrogate. The stated gluing, isometry, discriminant and submodule operations serve the actual U(3), swap, Dawes complement/glue and Sterk cusp requirements. Retain the 75 invariant-lattice and 128 definite-class requirements with their actual root and glue inclusions. A lattice reduction of a primitive totally isotropic submodule P↪L uses the literal fixed-value quotient P^⊥/P with its actual perpendicular, relation factor and projection, then the finite-free nondegenerate lattice refinement. This is the primitive domain of [IsotropicReductionData](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Lattices/Valued/IsotropicReduction.lean); a nonsaturated relation instead belongs to the ordinary formed quotient at BilinModule@2. In [isotropic-quotient-v2.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/isotropic-quotient-v2.cas), e in U(2)⊥⟨2⟩ is primitive of divisibility two, and e^⊥/ℤe is ⟨2⟩ through the actual projection. Reject the [nonprimitive lattice refinement](https://github.com/dzackgarza/cas-dsl/blob/main/tests/spike/negative/nonprimitive-isotropic-reduction.cas) for 2ℤe, not by silently saturating it. Divisibility one is a separate admission for an even integral hyperbolic splitting, not for reduction. Start with these independent actual-map controls before the specialized orbit
algorithms. For L=U(2) with ordered basis e,f and Gram [[0,2],[2,0]],
take H generated by the class of e/2. The even-overlattice pullback has
basis e/2,f, Gram [[0,1],[1,0]], and inclusion L→L_H has matrix
diag(2,1) in these bases. Check the actual inclusion and π restriction,
L_H/L≅H via the descended π, and L_H#=L_H with H^⊥=H and trivial
discriminant comparison. For L with Gram diag(2,2), the class of
(e+f)/2 generates a bilinear-isotropic order-two subgroup but has
quadratic value 1 mod 2ℤ. Reject it as even glue, before invoking an
engine constructor that might admit the resulting odd integral lattice.
Also execute the [nonmaximal-glue and selected action control](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/contracts/dsl.md#selected-overlattice-discriminant-comparison)
on U(2)⊥U(2), using the selected nonzero discriminant comparison and its
inverse. For an isometry stabilizing H the actual restrictions and the
descended discriminant action commute with that comparison; a map moving H
cannot be admitted as a self-map of the selected overlattice. Do not require
an arithmetic stabilizer solver for a supplied isometry. These tests are on
the selected subgroup and actual maps, not merely the order of the quotient. Later orbit/cusp/group-action interfaces need the precise source-level admissions and native map-returning procedures described in the local research; this table does not assert that all such algorithms have been selected.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
