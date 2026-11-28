# Additive Semigroups category implementation

Category: `cat.additive_semigroups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | additiveSemigroup(X,add;associative add) → AdditiveSemigroups; additiveMap(A,B,f;preserves add) → Hom(A,B). | Actual AdditiveSemigroups; required finite-table exposure. |
| @0 | toAdditiveMagma(A),toAdditiveMagma(f); add(A,x,y) via that selected action. | Required actual typed projection and agreement if not registered; reuse AdditiveMagmas@0. No zero or inverses from associativity. |

## Version 0

The associative finite additive tables and selected additive semigroup structures of the initial scalar/vector parents. Use the accepted AdditiveSemigroups declaration and the actual operation-preserving projection to AdditiveMagmas; complete the typed structural action if absent. Addition is the selected underlying additive map, not a second local evaluator. No zero or inverse follows from associativity.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
