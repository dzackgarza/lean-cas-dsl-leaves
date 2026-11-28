# Bil Wform category implementation

Category: `cat.bil_wform`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Actual scalar-valued bilinear forms over Q and Z on the selected finite-dimensional/free modules; retain carrier and scalar value module, form map and actual form-preserving morphisms. Use fam.bil_wform, fun.bil_wform.carrier, obj.bil_wform.formed/integral_form and mor.bil_wform.from_module_maps, together with the actual pairing and carrier/value maps registered in Modules/Bilinear/Valued/Constructions. Co-develop the ordinary module and selected form interfaces.

## Version 1

Extend to the admitted integral root-lattice forms, metric dual and discriminant, actual to_dual and to_discriminant maps, and cokernel with its projection and mediating map. Use obj.bil_wform.metric_dual/discriminant/cokernel, mor.bil_wform.to_metric_dual/to_discriminant/cokernel_projection/cokernel_desc and the declared cokernel port. Include actual selected quotient/subobject and invariant maps, not merely determinant or cardinality. The required dual/nondegeneracy and integral hypotheses come from the formal declarations.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
