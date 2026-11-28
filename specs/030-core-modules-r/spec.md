# Core Modules R category implementation

Category: `cat.core_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For M,N∈Ob(Mod_R), e:M≅N determines M⟶_Core(Mod_R)N with actual forward/inverse linear maps. | Actual Core(Mod_R). |
| @0 | Rank_R:Core(Mod_R)⥤Disc(Cardinal), M↦⟨Module.rank R M⟩; Ann_R:Core(Mod_R)⥤Disc(Ideal R), M↦⟨Module.annihilator R M⟩. Both map actions take an actual module isomorphism to the equality arrow on the resulting objects. Compare Disc(Ideal R) with the core of the actual ideal inclusion category, and use its inclusion to Ideal(R) for subsequent ideal operations. The annihilator denotes the ideal {r∈R:∀m∈M,r·m=0}, not its index or a generator. | fun.modules.rank, fun.modules.annihilator; meth.rank, meth.dim, meth.annihilator on their admitted receiver routes. For restricted integer residue modules compute actual ideal, not the cardinality. |
| @1 | Aut:Core(Mod_R)⥤Groups and End:Core(Mod_R)⥤Monoids, actual module automorphism group and linear endomorphism monoid. Induced arrows by conjugation along actual module isomorphisms; Aut(M)≅Units(End(M)) in Groups with both maps. Supported explicitly selected coordinate presentations; no infinite-group enumeration implied. | fun.core_modules_r.automorphisms, fun.core_modules_r.endomorphisms, cell.core_modules_r.automorphisms_units, at the admitted finite and explicitly supplied coordinate automorphism/endomorphism presentations; no requirement to enumerate infinite groups. Keep actual endomorphisms and inverse maps. |
| @1 | Extend Rank_R,Ann_R and actual core isomorphisms to selected polynomial and integral presented modules. The targets remain Disc(Cardinal) and Disc(Ideal R). | Same rank and ideal-valued functors, with actual scalar and relation presentation; no arbitrary enumeration of automorphism groups over infinite domains. |

## Version 0

Actual isomorphisms of the rational finite-dimensional, integer free and selected residue modules of Modules@0. Use fun.modules.rank: Core(Mod_R) -> Cardinals and fun.modules.annihilator: Core(Mod_R) -> Ideals(R) in Modules/Rank and Operations. Rank is the selected cardinal-valued Module.rank, equal to cardinality of a basis index set when the admitted basis/rank hypotheses apply. Matrix rank is its value on the domain of the actual image mono; finite natural dimension is the explicit finite-cardinal observation. Rank does not silently change codomain with the selected presentation; the restricted residue module over Z is torsion, not rank-one free. Compute the annihilator of the actual integer restricted regular module using its scalar quotient and return the actual ideal in Ideals(Z). Co-develop Cardinals and Ideals@0, retaining actual isomorphism maps.

## Version 1

Extend to the actual polynomial and finitely presented integral modules of Modules@1 as demanded by the declared rank, cardinality and annihilator interfaces. Include the integer free lattices and their selected finite quotients. Retain actual scalar parameters, isomorphism and subquotient maps; a countable carrier alone determines neither rank nor annihilator.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
