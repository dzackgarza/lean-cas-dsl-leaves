# Core Subobjects Modules R category implementation

Category: `cat.core_subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | coreIso(S,T,e) → Hom_Core(Subobjects)(S,T), with forward/inverse squares and composition; rank(S) → Cardinal, rank(e) → equality arrow between actual rank values. | Actual Core(Subobjects(Mod_R)); fun.subobjects_modules.rank, meth.subobject_dim. |
| @1 | Extend selected isomorphisms/rank and induced core forgetful action to integral and polynomial subobject domains of Subobjects(Modules)@1. | Same functor, actual coefficient ring and inclusion. Core of fun.subobjects_modules.forget retains the actual core arrow. |

## Version 0

Actual isomorphisms of selected rational finite-dimensional subobjects, with both inverse maps, their ambient/inclusion data and fun.subobjects_modules.rank: Core(Subobjects(Mod_R)) -> Cardinals. The dim method uses the actual rank value. Equality of ranks is not an isomorphism or equality of subobjects.

## Version 1

Extend the invariant and actual comparison actions to the selected integral and polynomial subobjects of Subobjects(Modules)@1. Retain their coefficient ring and submodule presentation. Use the declared module rank and actual comparison maps, not ranks of guessed carriers.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
