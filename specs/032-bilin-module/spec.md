# Bilin Module category implementation

Category: `cat.bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For commutative R and W∈Ob(Mod_R), a fixed-value object B=(M,b)∈Ob(BilinModule(R,W)) with b∈B_R(M,M;W). An arrow f:B⟶C is an R-linear map of carriers preserving b exactly in the fixed W. | obj.bilin_module.bilinear_form; actual fixed-value BilinModuleCat morphism type. W is fixed within this fibre. |
| @0 | Forget:BilinModule(R,W)⥤Mod_R and FixedValue:BilinModule(R,W)⥤BilWForm(R), the latter sends (M,b) to (M,W,b) and f to (f,id_W). Their selected carrier comparison is the actual natural isomorphism. | fun.bilin_module.forget, fun.bilin_module.fixed_value, cell.bilin_module.carrier_routes. |
| @0 | For B=(M,b), N an actual Submodule R M, restrict(B,N)∈Ob(BilinModule(R,W)) with pairing b restricted along N↪M. Its defining arrow restrict(B,N)⟶_BilinModule(R,W)B uses the actual module inclusion. | obj.bilin_module.restriction, mor.bilin_module.restriction_inclusion, mor.sets.restricted_form_pairing. |
| @0 | The selected restriction lift is a lift of the mono along the actual declared functor, with typed object, defining map and both base comparison maps, as specified at Arrows(BilinModule). | See [Arrows(BilinModule)@0](../033-arrows-bilin-module/spec.md#mathematical-api), the source of lift.bilin_module.restrict. |
| @0 | For fixed R,W, Bil_{R,W}(M)=Hom_R(M⊗_R M,W) is an R-module (R commutative), contravariant in M by pullback f^*b=b∘(f⊗f). The fixed-value category is its category of elements after decoding. Compute addition and scalar multiplication of forms at the same M,W and pullback of actual linear maps; these are operations of the form module, not addition of arbitrary formed objects.  | FOUNDATIONS 15.1–15.2; actual tensor/Hom functor and elements construction. |
| @0 | For b, evaluate, transpose b^t(x,y)=b(y,x), diagonal q_b(x)=b(x,x) as the corresponding quadratic map (retain its domain/value), symmetric/skew/alternating predicates and left/right adjoint, radical and defect maps via Mod_R. For symmetric b the radical submodule gives the quotient by which b descends; more generally descent along M→M/S requires S contained in both radicals. Preserve the value module W and quotient map.  | FOUNDATIONS §§16–18; actual quadratic construction, not polarization divided by 2 without its hypothesis. |
| @0 | For forms b,c at fixed W, orthogonal sum on M⊕N has pairing b⊕c((x,y),(x′,y′))=b(x,x′)+c(y,y′) and actual orthogonal injections. Scaling by a scalar or value endomorphism uses actual postcomposition. Orthogonal complement of S↪M is the kernel of the restricted adjoint M→Hom_R(S,W), x↦b(x,i_S(-)); for nonsymmetric forms distinguish left and right complement. On admitted finite projective/perfect restrictions, choose the actual orthogonal splitting when the direct-sum comparison holds. | FOUNDATIONS §§15,18,22,28; actual kernel and form restriction, orthogonal sum is not a categorical coproduct in general. |
| @1 | For α:W⟶_Mod_R W', ChangeValue_α:BilinModule(R,W)⥤BilinModule(R,W') sending b to α∘b and preserving the actual carrier maps; for q:R⟶_CommRing S, BaseChange_q:BilinModule(R,W)⥤BilinModule(S,S⊗_R W) with selected scalar-extension map action. | fun.bilin_module.change_value, fun.bilin_module.base_change. Actual parameters and tensor/coefficient maps. |
| @1 | The selected change-value restriction uses the actual four lift outputs at the registered arrow interface and its actual induced factor map. | See [Arrows(BilinModule)@1](../033-arrows-bilin-module/spec.md#mathematical-api), the source of lift.bilin_module.change_value_restriction. |
| @1 | Extend the same object/map actions and restriction to the admitted integral modules and actual composed-lift outputs. | Same declarations and the actual arrow-lift interface. |
| @1 | For selected base change and value change, compute induced form maps, changes of radicals/orthogonals with their actual comparison arrows. For finite projective source of the curried Hom, the Hom base-change comparison is an isomorphism; if the scalar extension is also flat, the corresponding kernel comparison is an isomorphism. Without these hypotheses use the actual comparison and changed kernel, not equality by construction. For nondegenerate fraction-field scalar forms use BilWForm/IntegralLattice dual and discriminant interfaces.  | FOUNDATIONS §§15.5–15.6,24–26,31.2c; actual scalar-change and lift comparisons. |

## Version 0

Selected finite-dimensional rational modules M and W, actual bilinear map M x M -> W and morphisms with their carrier/value maps and compatibility. Use fam.bilin_module, obj.bilin_module.bilinear_form, fun.bilin_module.forget/fixed_value and actual declared pairing/formed-map interfaces. Include the selected mono restriction and actual ordinary-kernel induced formed subobject; the restriction output retains object, hom, forward and backward maps via lift.bilin_module.restrict, and its declared factorization.

## Version 1

Extend to the full selected change-value/base-change and composed-lift interfaces (fun.bilin_module.change_value/base_change, lift.bilin_module.change_value_restriction and the actual registered lift plans). Retain actual preceding output objects/maps, all dependent scalar/value parameters, comparisons, and nonzero factorization mediators. For the declared rational degenerate-plane workload all 22 bindings and both full lift continuations use their actual outputs; no generic square is replaced by a canonical zero representative. Develop with the corresponding arrow/subobject versions and ordinary exact module maps. Extend the integral carrier/value domains needed by the declared lattice interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
