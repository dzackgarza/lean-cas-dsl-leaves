# Magmas category implementation

Category: `cat.magmas`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | magma(X,m:X×X→X) → Magmas; hom(M,N,f:U(M)→U(N);f(m(x,y))=m'(f(x),f(y))) → Hom(M,N). | clf.sets.binary_operation total category and actual map law; required selected finite-table constructor exposure. |
| @0 | multiply(M,x,y:U(M)) → U(M); forget(M) → U(M); forget(f) → actual carrier map. | Required general magma operation and agreement with selected monoid multiplication; clf.sets.binary_operation classifier-forget object/map action. No associativity or unit required. |

## Version 0

Actual finite nonempty labeled carriers with a supplied closed binary table, plus the selected multiplicative operation of the initial integer/rational/residue/monoid parents. Formal Magmas is the total of clf.sets.binary_operation (Algebra/Catalogue/Magmas). Preserve the chosen operation and actual carrier/operation-preserving maps. Expose the binary map M x M -> M on the selected operation; if a general magma evaluation row is absent, register it at this mathematical owner with agreement with existing op.monoids.mul on the selected forgetful action. No associativity or unit is presumed. Evaluate native supplied table or actual parent operation; no new multiplication semantics in the kernel.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
