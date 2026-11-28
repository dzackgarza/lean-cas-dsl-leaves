# Subobjects Modules R category implementation

Category: `cat.subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | span(R,M,selected finite generators) → subobject (S,i:S↪M); subobject(M,S,i;Mono i) → Subobjects(Mod_R); square of actual inclusions → hom. | obj.subobjects_modules.span at its declared field/coordinate domain; actual mono-arrow subobject construction. |
| @0 | domain(S) → Mod_R; inclusion(S) → Arr(Mod_R); forget(S) → Subobjects(Sets); each map action on the actual subobject morphism. | fun.subobjects_modules.domain, fun.subobjects_modules.inclusion, fun.subobjects_modules.forget; meth.submodule_domain and meth.submodule_inclusion. |
| @0 | dim(S) → Cardinal through selected core rank; membership and set_eq through the declared underlying-subobject predicate route; equalSubobjects(S,T) → Prop in the same selected ambient, extensional comparison of their inclusion images. | meth.subobject_dim, fun.subobjects_modules.rank (Core-owned); actual ambient equality predicate; register selected module subobject equality if not already admitted. |
| @1 | Extend span/submodule, domain/inclusion/forget actions and selected membership/equality to polynomial constants and exact integral subobjects of Modules@1. | Same mathematical signatures, actual integer relation/inclusion data. Use the separately admitted polynomial/integral presentations, not rationalization. |

## Version 0

Finite-dimensional rational subspaces as actual submodules with their inclusion into the selected ambient module; spans of arbitrary finite families, exact kernel/image from actual linear maps and selected maps between subobjects. Use obj.subobjects_modules.span, fun.subobjects_modules.inclusion/domain/forget, and the actual kernel/image inclusion and factorization maps. Compare subobjects in their actual ambient (basis change need not change the subobject). Use exact subspace membership, rank through Core(Subobjects) and the selected carrier/subset action; retain actual defining maps.

## Version 1

Extend to the selected polynomial constants submodule and exact integral free-module subobjects, including the inclusions and kernel/image maps required by the formed/lattice constructions. Compare actual submodules via their selected inclusions; include the finite presented quotient maps and factorization/mediator actions when demanded. Do not replace an integral submodule with its rational span.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
