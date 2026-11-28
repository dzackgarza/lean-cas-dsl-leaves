# Modules R category implementation

Category: `cat.modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R∈Ob(Rings), Mod_R=ModuleCat R. Regular module R and V_n(R)=Fin(n)→R with coordinatewise module structure are objects of Mod_R. For q:R⟶_Rings S, restrictedRegular(R,S,q)∈Ob(Mod_R) has carrier U(S) and action (r,s)↦q(r)s. | obj.modules.regular, obj.modules.vectors, obj.modules_r.restricted_regular. |
| @0 | For M∈Ob(Mod_R), zero_M:PUnit⟶U(M) (the declared terminal source); scalarAction_{R,M}:U(R)×U(M)⟶U(M). Addition/negation use the actual selected additive-group structure. | op.modules.zero, op.modules.scalar_action; addition/negation from the declared additive group. |
| @0 | For K∈Ob(CommutativeRings), n∈ℕ and A∈U(Mat_n(K)), matrixLinearMap(A):V_n(K)⟶_Mod_K V_n(K). For admitted rectangular A:Fin(m)×Fin(n)→K, require its actual linear map V_n(K)⟶_Mod_K V_m(K) by matrix multiplication; a formula-defined function must supply the actual linearity admission. | mor.modules.matrix_linear_map; expose actual row_linear_map if present and rectangular/formula constructor if needed; a set map is not automatically a linear map. |
| @0 | For f:M⟶_Mod_R N, x:1⟶U(M), application is U(f)∘x:1⟶U(N). Actual linear identities, compositions and equality; fibre inclusion Mod_R⥤TotalModules on objects and arrows over id_R. | Actual linear-map type and declared point application/equality on admitted domains; fun.modules.fibre_inclusion. |
| @0 | For M,N∈Ob(Mod_R), product cone (P,p:P⟶_Mod_R M,q:P⟶_Mod_R N) and its linear mediator. For f:M⟶_Mod_R N, linearKernel(f)∈Ob(Mod_R) and its defining linear inclusion linearKernel(f)⟶M. | lim.modules.product, obj.modules.linear_kernel, mor.modules.linear_kernel_inclusion. |
| @0 | For subobject S=(i:L↪M) in Mod_R, domain(S)=L and ambient(S)=M as module objects, chosen inclusion i:L⟶_Mod_R M. For arrow f:M⟶N, kernelInclusion:Ker(f)⟶M and the two registered comparison arrows Ker(f)⇄linearKernel(f). | obj.modules.subobject_domain, obj.modules.subobject_ambient, incl.modules.chosen_subobject, mor.modules.kernel_inclusion, mor.modules.kernel_to_linear_kernel, mor.modules.linear_kernel_to_kernel. |
| @0 | For f:M⟶_Mod_R N, actual subquotient objects Coim(f),Im(f); coimageProjection:M⟶Coim(f), imageInclusion:Im(f)⟶N, coimageToImage:Coim(f)⟶Im(f) and inverse, factorThruImage:M⟶Im(f), factorThruCoimage:Coim(f)⟶N, coimageImageFactorization:M⟶N the actual composite. All arrows in Mod_R, with their actual chosen endpoints. | mor.modules.coimage_projection, mor.modules.image_inclusion, mor.modules.coimage_to_image, mor.modules.image_to_coimage, mor.modules.factor_thru_image, mor.modules.factor_thru_coimage, mor.modules.coimage_image_factorization. Use actual selected subquotients, not guessed bases. |
| @0 | For a∈U(Aut(M)), the actual forward and inverse maps M⟶_Mod_R M. | mor.modules.automorphism_forward, mor.modules.automorphism_backward. At admitted concrete linear maps. |
| @1 | For K=ℚ (selected field), P=Polynomial K as K-module, derivativeLinear:P⟶_Mod_K P is Polynomial.derivative as a K-linear map, with actual kernel. Constants subobject is the mono-arrow C:K⟶_Mod_K P induced by Polynomial.C, not just a set of constants. | Required formal K-linear derivative and constants module/subobject registration; initially Q. The scalar derivative Sets map is distinct. |
| @1 | For R=ℤ, finite free presentation f:R^m⟶_Mod_R R^n, presented module is coker(f)∈Ob(Mod_R), retaining actual quotient projection R^n⟶coker(f) and its relation submodule and factorization action. | Use actual accepted presentation and quotient constructions; expose missing selected presentation interfaces at lean-categories, retaining maps/relations and not just invariants. |
| @1 | Extend linear maps, scalar actions, kernels/subobject maps, quotients and comparisons to the selected polynomial and integral domains. For L∈Ob(BilWForm(R)), its carrier M and value W are objects of Mod_R; on a:L⟶L' the two actual component maps M⟶_Mod_R M' and W⟶_Mod_R W'. | Same module declarations; obj.modules.formed_carrier, obj.modules.formed_values, mor.modules.formed_carrier_map, mor.modules.formed_value_map; the actual formed inputs are supplied by BilWForm. |

## Version 0

A finite family a:S→U(M) corresponds by the free-module adjunction
to the actual linear map R^(S)→M. Its image is the generated submodule
with its epi–mono factorization. A reverse choice of generators is
the point of the actual FreeCover(R,S) fibre, not an inverse to the
span operation. For finite S use the actual finite-support/product
comparison. For M the regular module R, this is the ideal-generation
interface. The intrinsic rank of a linear map is the cardinal rank
of the domain of its actual image mono.


Fixed scalar ring R, initially Q (finite-dimensional vector spaces), Z (regular and finite free modules) and selected finite residue-ring regular modules. Include actual restriction of a regular residue-ring module along the integer quotient, with the resulting Z-module, not a free Z-module. Use fam.modules, obj.modules.regular, obj.modules.vectors, obj.modules_r.restricted_regular, op.modules.zero/scalar_action and the actual additive-group and fibre-inclusion actions. Include actual finite-dimensional coordinate-linear maps via mor.modules.matrix_linear_map/row_linear_map and the declared linearity evidence for formula-defined maps; all source/target/scalar parameters are retained. Addition uses the selected additive structure. Keep native basis/coordinate data and actual maps for later application/composition.

## Version 1

Extend to the polynomial module over Q, its actual constants inclusion and linear derivative, and selected exact finitely presented integral modules (including finite cokernels) needed by lattice and subquotient workloads. Establish the actual polynomial-module objects and derivative/constant morphisms at the formal owner. Include actual submodule, quotient and map representations and the comparison maps with their selected inputs. Use the module-arrow, subobject and quotient interfaces on the admitted domains; no general module classification is implied.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
