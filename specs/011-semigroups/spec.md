# Semigroups category implementation

Category: `cat.semigroups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | semigroup(X,m;associative m) → Semigroups; hom(S,T,f;preserves multiplication) → Hom(S,T). | clf.magmas.associative total category; expose the actual associative finite-table constructor and map if absent. |
| @0 | toMagma(S),toMagma(f) → actual magma and homomorphism; multiply(S,x,y) → U(S) via that selected underlying operation. | clf.magmas.associative forget; use Magmas@0, not a second multiplication algorithm. |
| @0 | isAssociative(m) → Prop on admitted explicit finite tables where demanded; admission uses the actual formal law. | Registered classifier; computed decision distinct from evidence. |

## Version 0

Associative finite tables and the actual semigroup structure forgotten from the initial monoid parents. Formal Semigroups is the total of clf.magmas.associative, with its actual classifier forget and morphism action. The selected operation is the underlying magma map; retain associativity evidence. No independent replacement product is required for a computation realized by the declared underlying action.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
