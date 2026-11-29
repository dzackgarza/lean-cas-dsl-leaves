# Core Groups category implementation

Category: `cat.core_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For G,H∈Ob(Groups), selected e:G≅H determines G⟶_Core(Groups)H, with actual inverse group homomorphisms and their composition. | Actual Core(GrpCat); use admitted isomorphism data, no inferred equality from order. |
| @0 | Aut:Core(Groups)⥤Groups and End:Core(Groups)⥤Monoids. Their objects are actual automorphism groups and endomorphism monoids; maps along e:G≅H are conjugation a↦e∘a∘e⁻¹. | fun.core_groups.automorphisms, fun.core_groups.endomorphisms. Actual whole homomorphism and inverse conjugation. |
| @0 | Registered comparison Aut(G)≅Units(End(G)) in Groups and its inverse; Center:Core(Groups)⥤Subobjects(Groups), G↦(Z(G)↪G) and e↦its actual restriction to the center together with e on the ambient. | cell.core_groups.automorphisms_units, fun.core_groups.centers. Retain actual inclusion and comparison. The computed automorphism group elements expose their actual forward/backward maps in Groups. |
| @0 | For finite G,H compute the actual isomorphism set Iso_Grp(G,H) as invertible points of the group hom object; decide nonemptiness and choose a forward/inverse map where demanded. It is a torsor under Aut(G) by precomposition when nonempty. Conjugation transports subgroups, center, commutator subgroup and action homomorphisms along the actual chosen iso. | FOUNDATIONS §§2,46; Group and Subobjects(Groups) actual maps. |
| @1 | Aut(G) is the group of group automorphisms, with composition, inverse, evaluation on points and actual generators or full finite extent. The inner map G→Aut(G), g↦(x↦gxg⁻¹), has image Inn(G) and kernel center(G); quotient comparison G/Z(G)≅Inn(G). Out(G)=Aut(G)/Inn(G), retaining its actual projection and conjugation action along group isos. | Actual group hom, kernel/image/normal quotient; core invariant construction, not a group hom from arbitrary G→H to Aut. |
| @1 | For finite groups, use order as cardinal, conjugacy-class cardinal data and subgroup invariants with their actual core actions. A computed invariant can rule out an isomorphism when unequal, but equality is not itself an isomorphism. Require selected actual maps for positive classification. | Cardinality and actual invariants through the core; finite-domain isomorphism problem. |

## Version 0

**Formal interface required:** Groups@0; actual group isomorphisms, inverse, automorphism object, conjugation and whole map action. Algebra/Automorphisms and AutomorphismArrows.

## Version 1

The actual finite-group isomorphism and automorphism-group computations over the extended finite group presentations, inner/outer groups, orbit transport and invariant comparisons. Invariants do not replace isomorphism choices.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
