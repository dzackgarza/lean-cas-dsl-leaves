# Core Groups category implementation

Category: `cat.core_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | coreIso(G,H,e:G≅H) → Hom_Core(G,H), forward(e),inverse(e),compose(e,d) retain actual group maps. | Actual Core(GrpCat); use admitted isomorphism data, no inferred equality from order. |
| @0 | aut(G) → Groups on Aut(G); autMap(e:G≅H):Aut(G)→Aut(H), α↦e∘α∘e⁻¹; end(G) → Monoids on End(G); endMap(e) by same conjugation. | fun.core_groups.automorphisms, fun.core_groups.endomorphisms. Actual whole homomorphism and inverse conjugation. |
| @0 | autUnitsComparison(G) → Aut(G)≅Units(End(G)) and inverse; center(G) → subgroup of G; centerMap(e) → actual induced subgroup map. | cell.core_groups.automorphisms_units, fun.core_groups.centers. Retain actual inclusion and comparison. The computed automorphism group elements expose their actual forward/backward maps in Groups. |

## Version 0

**Formal interface required:** Groups@0; actual group isomorphisms, inverse, automorphism object, conjugation and whole map action. Algebra/Automorphisms and AutomorphismArrows.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
