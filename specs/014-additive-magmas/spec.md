# Additive Magmas category implementation

Category: `cat.additive_magmas`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Finite labeled closed additive tables and the actual selected addition on the initial scalar and vector parents. Preserve the supplied addition map A x A -> A, actual carrier and additive maps. Use the accepted AdditiveMagmas declaration in Algebra/CatalogueRegistration. If the catalogue only supplies addition at AdditiveMonoids, establish the more general additive magma row and its actual comparison with that restriction upstream. Associativity, zero and inverses require their own evidence; do not use multiplicative operation selection to infer addition.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
