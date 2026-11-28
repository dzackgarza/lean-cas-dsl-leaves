# Core Modules R category implementation

Category: `cat.core_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Actual isomorphisms of the rational finite-dimensional, integer free and selected residue modules of Modules@0. Use fun.modules.rank: Core(Mod_R) -> Cardinals and fun.modules.annihilator: Core(Mod_R) -> Ideals(R) in Modules/Rank and Operations. Rank is the selected module rank; the restricted residue module over Z is torsion, not rank-one free. Compute the annihilator of the actual integer restricted regular module using its scalar quotient and return the actual ideal in Ideals(Z). Co-develop Cardinals and Ideals@0, retaining actual isomorphism maps.

## Version 1

Extend to the actual polynomial and finitely presented integral modules of Modules@1 as demanded by the declared rank, cardinality and annihilator interfaces. Include the integer free lattices and their selected finite quotients. Retain actual scalar parameters, isomorphism and subquotient maps; a countable carrier alone determines neither rank nor annihilator.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
