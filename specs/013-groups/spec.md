# Groups category implementation

Category: `cat.groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | group(X,m,u,j;group laws) → Groups; groupMap(G,H,f;preserves product and unit) → Hom(G,H). | Actual GrpCat constructors and formal laws; required supplied finite-table and GroupMap exposures. |
| @0 | cyclic(n:ℕ) → selected residue group; cyclicQuotient(n) → selected quotient group; symmetric(n:ℕ) → Sym(Fin(n)); unitsGroup(M) → group Mˣ. | obj.groups.cyclic, obj.groups.cyclic_quotient, obj.groups.symmetric, obj.groups.units. |
| @0 | inverse(G,x:U(G)) → U(G); toMonoid(G),toMonoid(f) → Monoids; multiplication/unit through that map. | op.groups.inverse, fun.groups.monoid, underlying Monoid operations. |
| @0 | identity(G) → G→G; trivial(G,H) → G→H; sign(n:ℕ) → Sym(Fin(n))→Multiplicative(ZMod(2)); kernel(f:G→H) → (K,i:K→G) with actual kernel mediator for compatible maps. | mor.groups.identity, mor.groups.trivial, mor.groups.sign, lim.groups.kernel; functorial kernel at Arrows(Groups). |
| @0 | product(G,H) → product group with both projections and pairing map (where selected). | lim.groups.product; actual group product cone. |
| @0 | cyclicResidueComparison(n) → actual quotient↔residue group isomorphism; byUnit(n) → (ZMod(n))ˣ→Aut(cyclicQuotient(n)) as a group homomorphism; apply it to the actual unit u to obtain the selected automorphism. | cmp.groups.cyclic_quotient_residue, mor.groups.cyclic_quotient_aut_by_unit; retain actual forward/inverse maps. |
| @0 | automorphismForward(G,a:Aut(G)) → G→G; automorphismBackward(G,a) → G→G. | mor.groups.automorphism_forward, mor.groups.automorphism_backward. Apply actual maps and compose them; not just the permutation of a printed label. |
| @0 | isAbelian(G),isCommutative(G) → Prop on selected finite group domains; finiteness/cardinality use selected underlying set. | prop.is_abelian, prop.is_commutative, prop.is_finite and meth.cardinality on their declared underlying routes. |

## Version 0

Finite group tables with an admitted unit and inverse map, cyclic/residue additive group presentations and their actual maps, finite permutation groups of the selected finite carriers, and the units of the admitted finite residue and rational/matrix monoids. Use Algebra/FiniteGroups, CyclicQuotients, GroupMaps, Units: fun.groups.monoid, op.groups.inverse, obj.groups.cyclic_quotient, mor.groups.cyclic_quotient_aut_by_unit and the registered quotient/presentation maps. Preserve actual unit evidence and the selected group law, identity, forward/inverse maps and composition. Include the finite automorphism groups and their actual elements/actions required by Core(Groups)@0. Use native GAP/Sage group operations. Do not treat the residue ring's additive law as its multiplication.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
