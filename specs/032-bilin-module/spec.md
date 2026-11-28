# Bilin Module category implementation

Category: `cat.bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Selected finite-dimensional rational modules M and W, actual bilinear map M x M -> W and morphisms with their carrier/value maps and compatibility. Use fam.bilin_module, obj.bilin_module.bilinear_form, fun.bilin_module.forget/fixed_value and actual declared pairing/formed-map interfaces. Include the selected mono restriction and actual ordinary-kernel induced formed subobject; the restriction output retains object, hom, forward and backward maps via lift.bilin_module.restrict, and its declared factorization.

## Version 1

Extend to the full selected change-value/base-change and composed-lift interfaces (fun.bilin_module.change_value/base_change, lift.bilin_module.change_value_restriction and the actual registered lift plans). Retain actual preceding output objects/maps, all dependent scalar/value parameters, comparisons, and nonzero factorization mediators. For the declared rational degenerate-plane workload all 22 bindings and both full lift continuations use their actual outputs; no generic square is replaced by a canonical zero representative. Develop with the corresponding arrow/subobject versions and ordinary exact module maps. Extend the integral carrier/value domains needed by the declared lattice interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
