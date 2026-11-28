# Bilin Module category implementation

Category: `cat.bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | bilinearForm(R,W,M,b:M→ₗ[R]M→ₗ[R]W) → BilinModule(R,W); hom(B,C,f; preserves pairing in W) → Hom(B,C). | obj.bilin_module.bilinear_form; actual fixed-value BilinModuleCat morphism type. W is fixed within this fibre. |
| @0 | forget(B),forget(f) → Mod_R; fixedValue(B),fixedValue(f) → BilWForm(R), retaining W and identity value map. | fun.bilin_module.forget, fun.bilin_module.fixed_value, cell.bilin_module.carrier_routes. |
| @0 | restrict(B,N≤U(B)) → B restricted to N; restrictionInclusion(B,N) → restrict(B,N)→B; restricted pairing via Sets. | obj.bilin_module.restriction, mor.bilin_module.restriction_inclusion, mor.sets.restricted_form_pairing. |
| @0 | The selected restriction lift returns the actual formed object and its defining map, with comparison maps and factorization on the registered arrow interface. | See [Arrows(BilinModule)@0](../033-arrows-bilin-module/spec.md#mathematical-api), the source of lift.bilin_module.restrict. |
| @1 | changeValue(α:W→W',B) → BilinModule(R,W'); changeValue(α,f) → actual induced fixed-value map; baseChange(q:R→S,B) → BilinModule(S,S⊗_R W); baseChange(q,f) → induced map. | fun.bilin_module.change_value, fun.bilin_module.base_change. Actual parameters and tensor/coefficient maps. |
| @1 | The selected change-value restriction uses the actual lifted object, defining map and comparison maps returned by the arrow interface. | See [Arrows(BilinModule)@1](../033-arrows-bilin-module/spec.md#mathematical-api), the source of lift.bilin_module.change_value_restriction. |
| @1 | Extend the fixed-value/forget/restriction actions to the admitted integral carriers, using the actual stages and maps of the composite lift. | Same declarations and the actual arrow-lift interface. |

## Version 0

Selected finite-dimensional rational modules M and W, actual bilinear map M x M -> W and morphisms with their carrier/value maps and compatibility. Use fam.bilin_module, obj.bilin_module.bilinear_form, fun.bilin_module.forget/fixed_value and actual declared pairing/formed-map interfaces. Include the selected mono restriction and actual ordinary-kernel induced formed subobject; the restriction output retains object, hom, forward and backward maps via lift.bilin_module.restrict, and its declared factorization.

## Version 1

Extend to the full selected change-value/base-change and composed-lift interfaces (fun.bilin_module.change_value/base_change, lift.bilin_module.change_value_restriction and the actual registered lift plans). Retain actual preceding output objects/maps, all dependent scalar/value parameters, comparisons, and nonzero factorization mediators. For the declared rational degenerate-plane workload all 22 bindings and both full lift continuations use their actual outputs; no generic square is replaced by a canonical zero representative. Develop with the corresponding arrow/subobject versions and ordinary exact module maps. Extend the integral carrier/value domains needed by the declared lattice interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
