# Modules R category implementation

Category: `cat.modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** Rings@0, AdditiveGroups@0; `fam.modules`, actual fixed-ring module objects, vector/matrix maps, scalar action, zero, products and map domains. Algebra/LinearAlgebra, Modules/CatalogueRegistration. Begin with regular/free modules and the restriction of the regular residue-ring module along the actual quotient from the integers (Modules/IntegerResidueModules, obj.modules_r.restricted_regular). Include actual module homomorphisms, not just carriers. Core(Modules), Ideals, Arrows, Subobjects and Quotients supply the selected rank, annihilator, kernel/image and quotient interfaces in the same algebraic frontier. A scalar-ring parameter is not a structural forgetful edge.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
