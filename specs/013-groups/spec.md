# Groups category implementation

Category: `cat.groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx03-complete-automorphism-arrows.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas), [rx03-cyclic-automorphisms.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx03-cyclic-automorphisms.cas), [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Selected cyclic/permutation/unit groups and actual maps, powers and inverses. [024-core-groups](../024-core-groups/spec.md)@0, [039-arrows-groups](../039-arrows-groups/spec.md)@0 and [040-subobjects-groups](../040-subobjects-groups/spec.md)@0 co-develop for kernels and conjugations.

**@1.** [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [original lattice specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/lattice_spec), [coxeter.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/coxeter.sage). Required closure: Actual generated isometry subgroup, hom to finite discriminant action, orbit/stabilizer and specified cosets; [024-core-groups](../024-core-groups/spec.md)@1, [039-arrows-groups](../039-arrows-groups/spec.md)@1, [040-subobjects-groups](../040-subobjects-groups/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), m:X×X⟶X, u:1⟶X, j:X⟶X satisfying the group laws, construct the actual GrpCat object G. For G,H∈Ob(Groups), f:U(G)⟶U(H) preserving product and unit determines G⟶_Groups H. | Actual GrpCat constructors and formal laws; required supplied finite-table and GroupMap exposures. |
| @0 | For n∈ℕ, Multiplicative(ZMod n), Multiplicative(ℤ/(nℤ)), Sym(Fin n) as their actual group objects; for M∈Ob(Monoids), its units group (M^×)∈Ob(Groups). | obj.groups.cyclic, obj.groups.cyclic_quotient, obj.groups.symmetric, obj.groups.units. |
| @0 | For G∈Ob(Groups), inverse_G:U(G)⟶U(G), inversion; forget:Groups⥤Monoids acts on G and actual group homomorphisms. Inversion is a Sets morphism, not generally a group homomorphism. | op.groups.inverse, fun.groups.monoid, underlying Monoid operations. |
| @0 | id_G:G⟶_Groups G, trivial_{G,H}:G⟶_Groups H, sign_n:Sym(Fin n)⟶_Groups Multiplicative(ZMod 2). For f:G⟶_Groups H, kernel cone K⟶G and mediators on group maps killed by f, with actual defining inclusion. | mor.groups.identity, mor.groups.trivial, mor.groups.sign, lim.groups.kernel; functorial kernel at Arrows(Groups). |
| @0 | For G,H∈Ob(Groups), a selected product cone (P,p:P⟶_Groups G,q:P⟶_Groups H) and its group-hom pairing map with the projection equations. | lim.groups.product; actual group product cone. |
| @0 | For n∈ℕ, actual group isomorphism e_n:Multiplicative(ℤ/(nℤ))≅Multiplicative(ZMod n). byUnit_n:(ZMod n)^×⟶_Groups Aut(Multiplicative(ℤ/(nℤ))). Its value at u is a point of the underlying automorphism group, the actual group automorphism of the quotient. | cmp.groups.cyclic_quotient_residue, mor.groups.cyclic_quotient_aut_by_unit; retain actual forward/inverse maps. |
| @0 | For a∈U(Aut(G)), forward_G(a),backward_G(a):G⟶_Groups G, the actual inverse group homomorphisms. | mor.groups.automorphism_forward, mor.groups.automorphism_backward. Apply actual maps and compose them; not just the permutation of a printed label. |
| @0 | On selected finite group objects, decide the declared commutativity/abelianness/finiteness propositions at the actual classifier domains; cardinality uses the selected underlying-set/core functor and returns a cardinal object. | prop.is_abelian, prop.is_commutative, prop.is_finite and meth.cardinality on their declared underlying routes. |
| @0 | Integer powers in the selected cyclic group use its actual group operation and inverse. A supplied group element determines the homomorphism from the infinite cyclic group and its image. | RX03 cyclic automorphisms and cyclic quotient. |
| @0 | FreeGroup(S) on a finite set of generator labels has unit S→U(F(S)); compute reduced-word evaluation, multiplication and inverse, and the actual unique hom to G extending a supplied generator family. A generated subgroup has its actual inclusion and free-group augmentation. A relation quotient uses normal closure and its actual quotient hom, with maps out given by compatible images of generators. | FOUNDATIONS free-group adjunction; GAP native free groups and selected presentation maps. |
| @0 | For admitted finite groups compute products, equalizers, pullbacks and quotient by a selected normal subgroup with all mediators. The trivial group is initial and terminal. For a group action retain G,X and the action hom G→Aut_Set(X); compute actual orbit, orbit quotient, stabilizer, transporter fibre, and the orbit-stabilizer comparison G/Stab(x)≅orbit(x). | Ordinary group universal properties; group action and stabilizer at the formal owner; finite action interface needed before any lattice application. |
| @0 | For fixed G,H the mapping object Hom_Grp(G,H) has identity/composition/evaluation; supplied generator-image maps retain their defining relation compatibility. For finite groups compute the actual kernel, image, coimage and canonical quotient comparison and induced squares. | Arrows(Groups) and Subobjects(Groups). |
| @1 | For supplied generators in a concrete selected group G, return the generated subgroup with inclusion and actual generator-image homomorphisms where the relations are admitted. | Research #8 and coxeter.sage cyclic_subgroup/subgroup_generated_by; finite discriminant and supplied integral matrix group presentations. |
| @1 | For an admitted normal subgroup N↪G form G/N with quotient map and factorization. For arbitrary subgroups form the selected coset and double-coset orbit sets (not quotient groups unless normal); preserve representative choices. | Research #8 cusp/stabilizer and discriminant image workflows; Subobjects(Groups)@1. |
| @1 | For selected action ρ:G→Sym(X), evaluate ρ(g)(x); return the actual orbit and stabilizer inclusion, transporter and orbit comparison where the action domain admits those computations. For finite discriminant modules use their actual finite actions; for indefinite lattices use the source-prescribed supported orbit and stabilizer procedures. Orbit sets are π₀ of the action groupoid, not the homotopy quotient itself. | Research #8, original coxeter.sage and lattice specification; full O, O⁺ and discriminant kernel distinguished. |

## Version 0

Finite group tables with an admitted unit and inverse map, cyclic/residue additive group presentations and their actual maps, finite permutation groups of the selected finite carriers, and the units of the admitted finite residue and rational/matrix monoids. Use Algebra/FiniteGroups, CyclicQuotients, GroupMaps, Units: fun.groups.monoid, op.groups.inverse, obj.groups.cyclic_quotient, mor.groups.cyclic_quotient_aut_by_unit and the registered quotient/presentation maps. Preserve actual unit evidence and the selected group law, identity, forward/inverse maps and composition. Include the finite automorphism groups and their actual elements/actions required by Core(Groups)@0. Use native GAP/Sage group operations. Do not treat the residue ring's additive law as its multiplication.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Version 1

Research #8 concrete group presentations and actions: subgroup generation, actual homomorphisms, action/orbit and stabilizer data, and selected coset/normal quotient operations on finite discriminant groups and the supported integral matrix groups. No arbitrary finitely presented group algorithms are assigned.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
