# Groups category implementation

Category: `cat.groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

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

## Version 0

Finite group tables with an admitted unit and inverse map, cyclic/residue additive group presentations and their actual maps, finite permutation groups of the selected finite carriers, and the units of the admitted finite residue and rational/matrix monoids. Use Algebra/FiniteGroups, CyclicQuotients, GroupMaps, Units: fun.groups.monoid, op.groups.inverse, obj.groups.cyclic_quotient, mor.groups.cyclic_quotient_aut_by_unit and the registered quotient/presentation maps. Preserve actual unit evidence and the selected group law, identity, forward/inverse maps and composition. Include the finite automorphism groups and their actual elements/actions required by Core(Groups)@0. Use native GAP/Sage group operations. Do not treat the residue ring's additive law as its multiplication.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
