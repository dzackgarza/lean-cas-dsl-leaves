# Schemes Over Ring category implementation

Category: `cat.schemes_over_ring`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | specPolynomialOver(R) → SchemeOver(Spec R) on Spec(R[x]); specMvPolynomialOver(R,n) → SchemeOver(Spec R) on Spec(R[x₀,…,xₙ₋₁]). | family.schemes_over_ring, obj.schemes_over.spec_polynomials, obj.schemes_over.spec_mv_polynomials; actual structure map from the chosen coefficient inclusion. |
| @0 | relativeSpec(A:Algebra_R) → object (Spec A→Spec R); relativeSpecMap(f:A→ₐ[R]B) → Spec B→Spec A over Spec R; retain structural morphism and actual commuting triangle. | Actual relative affine construction/action; register a general form only if required by the declared domain. The fixed placements are formal, not new numerical leaf methods. |

## Version 0

The selected scheme over Spec(R) from an actual R-algebra of the preceding version. Use family.schemes_over_ring and obj.schemes_over.spec_polynomials/spec_mv_polynomials (Algebra/Schemes). Retain the selected map to Spec(R) induced by the actual coefficient map, not just the underlying scheme. These placements are formal unless a declared computation is demanded.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
