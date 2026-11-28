# Modules R category implementation

Category: `cat.modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | regular(R) → Mod_R on R; vectors(R,n) → Mod_R on Rⁿ; restrictedRegular(R,S,q:R→S) → Mod_R on S with action r·s=q(r)s. | obj.modules.regular, obj.modules.vectors, obj.modules_r.restricted_regular. |
| @0 | zero(M) → 1→U(M); scalarAction(R,M,r:R,x:U(M)) → U(M); additive structure through selected total-module action. | op.modules.zero, op.modules.scalar_action; addition/negation from the declared additive group. |
| @0 | matrixLinearMap(n,K,A:Matₙ(K)) → Hom_Mod_K(Kⁿ,Kⁿ); row/coordinateLinearMap(R,A) → Hom_Mod_R(Rⁿ,Rᵐ) with actual m,n and linearity evidence. | mor.modules.matrix_linear_map; expose actual row_linear_map if present and rectangular/formula constructor if needed; a set map is not automatically a linear map. |
| @0 | apply(f:M→N,x:M) → N; compose(f,g),id(M),equalMaps(f,g); fibreInclusion(M),fibreInclusion(f) → TotalModules, same base. | Actual linear-map type and declared point application/equality on admitted domains; fun.modules.fibre_inclusion. |
| @0 | product(M,N) → Mod_R cone with both linear projections and lift; linearKernel(f) → selected kernel module; inclusion(f) → kernel(f)→M. | lim.modules.product, obj.modules.linear_kernel, mor.modules.linear_kernel_inclusion. |
| @0 | subobjectDomain(S),subobjectAmbient(S) → Mod_R; chosenSubobjectInclusion(S) → domain(S)↪ambient(S); kernelInclusion(f) and comparisons kernelToLinearKernel(f),linearKernelToKernel(f). | obj.modules.subobject_domain, obj.modules.subobject_ambient, incl.modules.chosen_subobject, mor.modules.kernel_inclusion, mor.modules.kernel_to_linear_kernel, mor.modules.linear_kernel_to_kernel. |
| @0 | coimageProjection(f:M→N):M→Coim(f); imageInclusion(f):Im(f)→N; coimageToImage(f):Coim(f)≅Im(f) forward, imageToCoimage(f) inverse; factorThruImage(f):M→Im(f); factorThruCoimage(f):Coim(f)→N; coimageImageFactorization(f):M→N via actual projection/comparison/inclusion. | mor.modules.coimage_projection, mor.modules.image_inclusion, mor.modules.coimage_to_image, mor.modules.image_to_coimage, mor.modules.factor_thru_image, mor.modules.factor_thru_coimage, mor.modules.coimage_image_factorization. Use actual selected subquotients, not guessed bases. |
| @0 | automorphismForward(R,M,a:Aut(M)) → M→M; automorphismBackward(R,M,a) → M→M. | mor.modules.automorphism_forward, mor.modules.automorphism_backward. At admitted concrete linear maps. |
| @1 | polynomialModule(K) → Mod_K on K[x]; derivativeLinear(K) → K[x]→ₗ[K]K[x]; constantsSubmodule(K) → actual selected subobject in that module; constants inclusion. | Required formal K-linear derivative and constants module/subobject registration; initially Q. The scalar derivative Sets map is distinct. |
| @1 | finitelyPresented(R,generators,relations) → Mod_R and actual presentation/quotient maps, for the admitted integral relation presentations. | Use actual accepted presentation and quotient constructions; expose missing selected presentation interfaces at lean-categories, retaining maps/relations and not just invariants. |
| @1 | Extend linear-map, kernel, subobject, quotient, comparison and scalar operations to the admitted polynomial and integral modules. For a selected formed object L and morphism a:L→L', formedCarrier(L),formedValues(L) → Mod_R, formedCarrierMap(a),formedValueMap(a) → actual module maps. | Same module declarations; obj.modules.formed_carrier, obj.modules.formed_values, mor.modules.formed_carrier_map, mor.modules.formed_value_map; the actual formed inputs are supplied by BilWForm. |

## Version 0

Fixed scalar ring R, initially Q (finite-dimensional vector spaces), Z (regular and finite free modules) and selected finite residue-ring regular modules. Include actual restriction of a regular residue-ring module along the integer quotient, with the resulting Z-module, not a free Z-module. Use fam.modules, obj.modules.regular, obj.modules.vectors, obj.modules_r.restricted_regular, op.modules.zero/scalar_action and the actual additive-group and fibre-inclusion actions. Include actual finite-dimensional coordinate-linear maps via mor.modules.matrix_linear_map/row_linear_map and the declared linearity evidence for formula-defined maps; all source/target/scalar parameters are retained. Addition uses the selected additive structure. Keep native basis/coordinate data and actual maps for later application/composition.

## Version 1

Extend to the polynomial module over Q, its actual constants inclusion and linear derivative, and selected exact finitely presented integral modules (including finite cokernels) needed by lattice and subquotient workloads. Establish the actual polynomial-module objects and derivative/constant morphisms at the formal owner. Include actual submodule, quotient and map representations and the comparison maps with their selected inputs. Use the module-arrow, subobject and quotient interfaces on the admitted domains; no general module classification is implied.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
