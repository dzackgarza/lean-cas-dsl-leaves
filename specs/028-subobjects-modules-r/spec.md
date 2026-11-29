# Subobjects Modules R category implementation

Category: `cat.subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For field K and n∈ℕ, S:1⟶𝒫(U(V_n(K))), the submodule span(K,S) yields the mono-arrow span_K(S)↪V_n(K) as an object of Subobjects(Mod_K). More generally an admitted i:L↪M in Mod_R is a subobject; its maps are commuting squares of such monos. | obj.subobjects_modules.span at its declared field/coordinate domain; actual mono-arrow subobject construction. |
| @0 | Domain:Subobjects(Mod_R)⥤Mod_R, Inclusion:Subobjects(Mod_R)⥤Arr(Mod_R), Forget:Subobjects(Mod_R)⥤Subobjects(Sets), including their actual square actions. | fun.subobjects_modules.domain, fun.subobjects_modules.inclusion, fun.subobjects_modules.forget; meth.submodule_domain and meth.submodule_inclusion. |
| @0 | Dimension means cardinal-valued rank:Core(Subobjects(Mod_R))⥤Cardinals. Membership and set_eq use the actual underlying mono and predicate functors. For S,T with a common actual ambient, extensional equality compares the images of their inclusions, i.e. the corresponding submodules, not their chosen bases. | meth.subobject_dim, fun.subobjects_modules.rank (Core-owned); actual ambient equality predicate; register selected module subobject equality if not already admitted. |
| @0 | For fixed M, submodules with their chosen mono representatives yield the actual inclusion poset; compute sum as image of the copairing S⊕T→M and intersection as pullback S×_M T, with the comparison maps and inclusion in M. Bottom and top are 0↪M and id_M. For finite families use sums/intersections and corresponding universal factorizations. Equality means equality over the actual ambient. | Actual Submodule lattice, biproduct/image and pullback. |
| @0 | For f:M→N, inverse image of T↪N is pullback, direct image of S↪M is im(f∘i_S); give actual squares/factorization and the adjunction on fixed-ambient submodule posets. For S⊆T⊆M return the unique inclusion S→T, and quotient T/S with the actual projection and induced mono into M/S. | Mathlib Submodule.map/comap, quotient and third-isomorphism comparison; actual linear maps. |
| @0 | For a finite family a:S→U(M), span is im(F_R(S)→M) with free cover and inclusion. For y∈M decide membership via factorization through that inclusion; select coefficients in the fibre of the free cover when asked. Choose a generating cover or (on admitted free domains) a basis framing, retain both maps of any coordinate iso. Linear independence is injectivity of the free extension, spanning is epimorphy, basis iff both. | FOUNDATIONS §§13,73–74; FreeCover/BasedModule comparison and actual span membership. |
| @0 | For finite-dimensional vector spaces, compute basis extension and complement selection as an actual splitting M≅S⊕C respecting the inclusion of S; compare the quotient M/S with C via the projection. This is a choice of complement, not a canonical submodule determined by dimension. | Actual split short exact sequence, framing and quotient. |
| @1 | Extend mono-arrow objects, span and equality where admitted to the actual polynomial constants and integral submodules and retain the selected inclusions and map actions. | Same mathematical signatures, actual integer relation/inclusion data. Use the separately admitted polynomial/integral presentations, not rationalization. |
| @1 | Extend sum/intersection, map/comap, inclusion, generating covers and quotients to exact integral and polynomial module presentations. Over a PID, saturation of S in a finite free M is {m:∃r≠0,rm∈S} with actual inclusion and quotient; compute it via fraction-field span intersected with M. Primitive iff M/S torsion-free. Preserve integral submodules rather than comparing only rational spans. | FOUNDATIONS §28.1, §§73–78; PID submodule and saturation constructions. |

## Version 0

Finite-dimensional rational subspaces as actual submodules with their inclusion into the selected ambient module; spans of arbitrary finite families, exact kernel/image from actual linear maps and selected maps between subobjects. Use obj.subobjects_modules.span, fun.subobjects_modules.inclusion/domain/forget, and the actual kernel/image inclusion and factorization maps. Compare subobjects in their actual ambient (basis change need not change the subobject). Use exact subspace membership, rank through Core(Subobjects) and the selected carrier/subset action; retain actual defining maps.

## Version 1

Extend to the selected polynomial constants submodule and exact integral free-module subobjects, including the inclusions and kernel/image maps required by the formed/lattice constructions. Compare actual submodules via their selected inclusions; include the finite presented quotient maps and factorization/mediator actions when demanded. Do not replace an integral submodule with its rational span.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
