# Bil Wform category implementation

Category: `cat.bil_wform`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | formed(R,M,W,b:M→ₗ[R]M→ₗ[R]W) → BilWForm(R); carrier(L) → Mod_R; carrier(a) → actual carrier map. | obj.bil_wform.formed, fun.bil_wform.carrier; actual variable-value category. W is part of L, not fixed to R. |
| @0 | fromModuleMaps(L,L',f:M→M',α:W→W';α(b(x,y))=b'(f(x),f(y))) → Hom(L,L'). | mor.bil_wform.from_module_maps. Actual carrier/value components and pairing are the respective Modules/Sets APIs; compose both actual maps. |
| @1 | changedValues(L,α:W→W') → formed object (M,W',α∘b); toChangedValues(L,α) → actual formed map; extendedScalars(q:R→S,L) → formed object with actual extended carrier/value modules; baseChange(q,L),baseChange(q,a). | obj.bil_wform.changed_values, mor.bil_wform.to_changed_values, obj.bil_wform.extended_scalars, fun.bil_wform.base_change. Use the actual selected coefficient and tensor maps. |
| @1 | integralForm(L) → BilWForm(R) on the selected integral lattice; rootA(n),rootADual(n),rootADiscriminant(n) → actual variable-value form objects; their named defining maps. | obj.bil_wform.integral_form, obj.bil_wform.root_lattice_a, obj.bil_wform.root_lattice_a_dual, obj.bil_wform.root_lattice_a_discriminant, mor.bil_wform.root_lattice_a_to_dual, mor.bil_wform.root_lattice_a_to_discriminant. |
| @1 | metricDual(R,L) → BilWForm(R); toMetricDual(R,L) → integralForm(L)→metricDual(L); discriminant(R,L) → BilWForm(R); toDiscriminant(R,L) → metricDual(L)→discriminant(L). | obj.bil_wform.metric_dual, obj.bil_wform.discriminant, mor.bil_wform.to_metric_dual, mor.bil_wform.to_discriminant. Actual domain/integral-lattice data and defining value maps. |
| @1 | cokernel(a:L→L') → C:BilWForm(R); projection(a):L'→C; desc(a,g:L'→T;a followed by g=0) → C→T with projection equation. | obj.bil_wform.cokernel, mor.bil_wform.cokernel_projection, mor.bil_wform.cokernel_desc, colim.bil_w_form.cokernel. Retain both carrier and value quotient maps. |

## Version 0

Actual variable-value bilinear forms over Q and Z on the selected finite-dimensional/free modules; retain carrier and selected value module (which need not be the scalar ring), form map and actual form-preserving morphisms. Use fam.bil_wform, fun.bil_wform.carrier, obj.bil_wform.formed/integral_form and mor.bil_wform.from_module_maps, together with the actual pairing and carrier/value maps registered in Modules/Bilinear/Valued/Constructions. Co-develop the ordinary module and selected form interfaces.

## Version 1

Extend to the admitted integral root-lattice forms, metric dual and discriminant, actual to_dual and to_discriminant maps, and cokernel with its projection and mediating map. Use obj.bil_wform.metric_dual/discriminant/cokernel, mor.bil_wform.to_metric_dual/to_discriminant/cokernel_projection/cokernel_desc and the declared cokernel port. Include actual selected quotient/subobject and invariant maps, not merely determinant or cardinality. The required dual/nondegeneracy and integral hypotheses come from the formal declarations.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
