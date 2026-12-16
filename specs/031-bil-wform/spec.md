# Bil Wform category implementation

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.bil_wform`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catbil_wform-bilwform) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [fixed B0 formed positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-formed-positives.cas.proposed). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

**@1.** [rx-lift-source-comparison.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-source-comparison.cas), [rx-lift-prescribed-stages.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx-lift-prescribed-stages.cas), [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas). Required closure: Selected ordinary module map and pairing → actual carrier/value components → kernel/restriction or changed-value comparison → actual formed map/factor, keeping all dependent stages. [025-modules-r](../025-modules-r/spec.md), [027-arrows-modules-r](../027-arrows-modules-r/spec.md), [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [032-bilin-module](../032-bilin-module/spec.md), [033-arrows-bilin-module](../033-arrows-bilin-module/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For commutative R, M,W∈Ob(Mod_R), b∈B_R(M,M;W)=M→ₗ[R]M→ₗ[R]W (the actual bilinear-map set), formed(R,M,W,b)∈Ob(BilWForm(R)) with pairing induced by the tensor-product lift. Carrier:BilWForm(R)⥤Mod_R on actual formed objects and arrows. | obj.bil_wform.formed, fun.bil_wform.carrier; actual variable-value category. W is part of L, not fixed to R. **Original source demand:** `fun.bil_wform.carrier`: [lattices.discriminant.a1](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/lattices.cas#L4); `obj.bil_wform.formed`: [formed.card.hyperbolic_variable](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-formed-positives.cas#L15). |
| @0 | For L=(M,W,b), L'=(M',W',b'), f:M⟶_Mod_R M' and α:W⟶_Mod_R W' with α(b(x,y))=b'(f(x),f(y)), the pair is L⟶_BilWForm(R)L'. | mor.bil_wform.from_module_maps. Actual carrier/value components and pairing are the respective Modules/Sets APIs; compose both actual maps. |
| @0 | For L=(M,W,b), preserve actual carrier/value functors and evaluate the tensor pairing on the supplied points. For commutative/appropriate handed R and b:M⊗R M→W, distinguish the two curried maps b_L:M→Hom_R(M,W), x↦(y↦b(x,y)), and b_R:M→Hom_R(M,W), y↦(x↦b(x,y)), with their actual Hom endpoints, left/right radical kernels, defect cokernels and associated maps; a symmetry or comparison is separately stated and justified before identifying b_L and b_R or their radicals. The lattice dual and discriminant continuation use b_L, matching L#≅Hom_ℤ(L,ℤ), x↦b_K(x,−), with actual relation, quotient and defect maps; on symmetric forms b_L=b_R by the symmetry hypothesis. For B=[[0,1],[0,0]] and b(x,y)=xᵀBy, b(e₂,−)=0 while b(−,e₂)≠0, so the left radical is span(e₂) and the right radical is span(e₁). | B0 formed.pairing.*; lattices.cas; FOUNDATIONS §§15–18; actual BilinModuleCat left/right curried adjoint, radical, defect cokernel maps. |
| @0 | For supplied (f,α) verify the actual pairing compatibility and retain both components; composition is componentwise. A supplied isomorphism retains inverse maps and the inverse square. | RX-LIFT whole formed equation and factor comparison; actual BilWForm morphism. |
| @1 | For L=(M,W,b), α:W⟶_Mod_R W', changedValues(L,α)=(M,W',α∘b)∈Ob(BilWForm(R)) and defining arrow (id_M,α):L⟶changedValues(L,α). For q:R⟶_CommRing S, baseChange(q):BilWForm(R)⥤BilWForm(S) with actual tensor-extended modules and pairing, and its actual map action. | obj.bil_wform.changed_values, mor.bil_wform.to_changed_values, obj.bil_wform.extended_scalars, fun.bil_wform.base_change. Use the actual selected coefficient and tensor maps. |
| @1 | For the selected integral lattice L over domain R, integralForm(L)∈Ob(BilWForm(R)). The actual rootA(n),rootADual(n),rootADiscriminant(n)∈Ob(BilWForm(ℤ)); named arrows rootA(n)⟶rootADual(n)⟶rootADiscriminant(n), retaining their carrier and value maps. | obj.bil_wform.integral_form, obj.bil_wform.root_lattice_a, obj.bil_wform.root_lattice_a_dual, obj.bil_wform.root_lattice_a_discriminant, mor.bil_wform.root_lattice_a_to_dual, mor.bil_wform.root_lattice_a_to_discriminant. **Original source demand:** `obj.bil_wform.root_lattice_a`: [lattices.card.a0](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/lattices.cas#L25); `mor.bil_wform.root_lattice_a_to_dual`: [lattices.discriminant.a1](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/lattices.cas#L4). |
| @1 | For admitted domain R and integral lattice L, metricDual(R,L),discriminant(R,L)∈Ob(BilWForm(R)), with their actual defining maps integralForm(L)⟶metricDual(R,L) and metricDual(R,L)⟶discriminant(R,L), including change of values. | obj.bil_wform.metric_dual, obj.bil_wform.discriminant, mor.bil_wform.to_metric_dual, mor.bil_wform.to_discriminant. Actual domain/integral-lattice data and defining value maps. |
| @1 | For a:L⟶_BilWForm(R)L', selected cokernel C∈Ob(BilWForm(R)), projection π:L'⟶C; for g:L'⟶T with g∘a=0, the mediator desc:C⟶T satisfying desc∘π=g. Actual defining carrier/value quotients and maps. | obj.bil_wform.cokernel, mor.bil_wform.cokernel_projection, mor.bil_wform.cokernel_desc, colim.bil_w_form.cokernel. Retain both carrier and value quotient maps. **Original source demand:** `colim.bil_w_form.cokernel`: [lattices.discriminant.a1](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/lattices.cas#L4). |
| @1 | For selected changes of value and scalar extension retain actual maps, comparison on pairings and composition. On a selected integral lattice use its actual dual/discriminant hypotheses. | RX-LIFT; #8 base change and twist; actual tensor/adjunction. |
| @1 | For a formed morphism (f,α), the ordinary variable-value cokernel is (coker f,coker α, b̄) where b̄([x],[y])=[b′(x,y)] only if b′(im f,M′) and b′(M′,im f) map to zero in coker α. In general the correct value quotient kills the submodule generated by im α and both cross terms, so the pairing descends; require the actual universal formed cokernel and its comparison, not the componentwise formula without hypotheses.  | Actual variable-value category universal property: every formed map killing (f,α) kills these cross terms; establish agreement with the accepted cokernel declaration before exposing it. |

## Version 0

Actual variable-value bilinear forms over Q and Z on the selected finite-dimensional/free modules; retain carrier and selected value module (which need not be the scalar ring), form map and actual form-preserving morphisms. Use fam.bil_wform, fun.bil_wform.carrier, obj.bil_wform.formed/integral_form and mor.bil_wform.from_module_maps, together with the actual pairing and carrier/value maps registered in Modules/Bilinear/Valued/Constructions. Co-develop the ordinary module and selected form interfaces.

## Version 1

Extend to the admitted integral root-lattice forms, metric dual and discriminant, actual to_dual and to_discriminant maps, and cokernel with its projection and mediating map. Use obj.bil_wform.metric_dual/discriminant/cokernel, mor.bil_wform.to_metric_dual/to_discriminant/cokernel_projection/cokernel_desc and the declared cokernel port. Include actual selected quotient/subobject and invariant maps, not merely determinant or cardinality. The required dual/nondegeneracy and integral hypotheses come from the formal declarations.
Execute the [selected formed-cokernel control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/formed-cokernel-v1.cas)
with both component projections and two distinct factors. For negative A₂
use the formal Gram G and the comparison of native dual coordinates with
the actual rational submodule G⁻¹ℤ². For the ordinary mixed-term control
the carrier quotient is ℤ and value quotient is zero; a componentwise
cokernel that leaves the value module ℤ is wrong.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
