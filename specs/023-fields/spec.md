# Fields category implementation

Category: `cat.fields`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** CommutativeRings@0; `clf.commutative_rings.field`, actual prime-residue proof and division/inversion domains; Fields and PrimeResidueFields. Begin with rational and prime-residue field parents and actual coefficient/forgetful actions.

## Version 1

**Formal interface required:** Version 0 extended to the actual nonidentity F9 presentations and their forward/backward comparison maps. Include all previously required presentation/transport cases.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
