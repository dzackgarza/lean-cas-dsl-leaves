# Core Modules R category implementation

Category: `cat.core_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcore_modules_r) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [modules.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/modules.cas), [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas). Required closure: Actual core invariant actions, selected iso and annihilator ideal target; [025-modules-r](../025-modules-r/spec.md)@0, [047-ideals-r](../047-ideals-r/spec.md) and [003-cardinals](../003-cardinals/spec.md).

**@1.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual core invariant actions, selected iso and annihilator ideal target; [025-modules-r](../025-modules-r/spec.md)@1, [047-ideals-r](../047-ideals-r/spec.md) and [003-cardinals](../003-cardinals/spec.md).

**@2.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7) and [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec). Required closure: Actual core invariant actions, selected iso and annihilator ideal target; [025-modules-r](../025-modules-r/spec.md)@2, [047-ideals-r](../047-ideals-r/spec.md) and [003-cardinals](../003-cardinals/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For M,N∈Ob(Mod_R), e:M≅N determines M⟶_Core(Mod_R)N with actual forward/inverse linear maps. | Actual Core(Mod_R). |
| @0 | Rank_R:Core(Mod_R)⥤Disc(Cardinal), M↦⟨Module.rank R M⟩; Ann_R:Core(Mod_R)⥤Disc(Ideal R), M↦⟨Module.annihilator R M⟩. Both map actions take an actual module isomorphism to the equality arrow on the resulting objects. Compare Disc(Ideal R) with the core of the actual ideal inclusion category, and use its inclusion to Ideal(R) for subsequent ideal operations. The annihilator denotes the ideal {r∈R:∀m∈M,r·m=0}, not its index or a generator. | fun.modules.rank, fun.modules.annihilator; meth.rank, meth.dim, meth.annihilator on their admitted receiver routes. For restricted integer residue modules compute actual ideal, not the cardinality. |
| @0 | For finite-dimensional vector spaces, isomorphism existence is equality of cardinal dimension, with an actual selected iso obtained from two chosen bases with the same index. Compute evaluation and inverse comparisons through those bases; for finite presented modules require an actual presentation comparison rather than using rank/annihilator alone.  | Actual basis cardinal theorem and Iso fibre (FOUNDATIONS §§2,13). |
| @0 | For the selected cyclic residue module ℤ/n over ℤ, rank is the rank after the declared module comparison, cardinality is that of the actual finite quotient, and annihilator is (n). | spike/modules.cas R01/R02; ideal-generators-v0.cas. |
| @0 | For f:M→N admitted as a finite-index morphism, index(f) is the cardinal of coker(f), with actual projection; identity has index one and zero map has index card(N) if finite. This is not enumeration index. End_R(M) and Aut_R(M) use composition and actual inverses at the selected module; compare the latter to units of End. | Original parity FR-065–066; Arrows(Mod_R), Quotients(Mod_R) and Core invariant functors. |
| @0 | Aut:Core(Mod_R)⥤Groups and End:Core(Mod_R)⥤Monoids, actual module automorphism group and linear endomorphism monoid. Induced arrows by conjugation along actual module isomorphisms; Aut(M)≅Units(End(M)) in Groups with both maps. Supported explicitly selected coordinate presentations; no infinite-group enumeration implied. | fun.core_modules_r.automorphisms, fun.core_modules_r.endomorphisms, cell.core_modules_r.automorphisms_units, at the admitted finite and explicitly supplied coordinate automorphism/endomorphism presentations; no requirement to enumerate infinite groups. Keep actual endomorphisms and inverse maps. |
| @1 | Extend Rank_R,Ann_R and actual core isomorphisms to selected polynomial and integral presented modules. The targets remain Disc(Cardinal) and Disc(Ideal R). | Same rank and ideal-valued functors, with actual scalar and relation presentation; no arbitrary enumeration of automorphism groups over infinite domains. |
| @1 | For finitely presented modules over ℤ compute invariant factors via a chosen Smith presentation, with actual iso M≅R^r⊕⊕R/(d_i) and its inverse. Decide iso using normalized invariant-factor ideals and rank on this domain; select iso via the two actual presentations. For any admitted module iso e transport the End ring/Aut group by conjugation; evaluate and compose actual endomorphisms, compute units/inverse on admitted maps, and solve the actual homomorphism constraints. Infinite automorphism groups are exact group objects with selected generators/coordinate presentations where supported, not enumerated sets.  | PID structure theorem and FOUNDATION §§73–78; End ring via Mod_R and unit comparison. |
| @1 | For selected finite integral module presentations compute actual isomorphism comparison via Smith presentations and the corresponding invariant-factor ideals, free rank and torsion submodule. Equality of invariants is not the selected map. | PID structure theorem, actual source/target presentation comparisons. |
| @2 | For a finite presentation on the selected polynomial-ring domain required by a geometric rank locus, the Fitting ideal is generated by the minors of the specified size, with its actual ideal/subobject and presentation comparison. | Research #9 Jacobian and rank-stratum presentations; use the actual Fitting ideal definition and selected geometric demand, not a general classification primitive. |

## Version 0

Actual isomorphisms of the rational finite-dimensional, integer free and selected residue modules of Modules@0. Use fun.modules.rank: Core(Mod_R) -> Cardinals and fun.modules.annihilator: Core(Mod_R) -> Ideals(R) in Modules/Rank and Operations. Rank is the selected cardinal-valued Module.rank, equal to cardinality of a basis index set when the admitted basis/rank hypotheses apply. Matrix rank is its value on the domain of the actual image mono; finite natural dimension is the explicit finite-cardinal observation. Rank does not silently change codomain with the selected presentation; the restricted residue module over Z is torsion, not rank-one free. Compute the annihilator of the actual integer restricted regular module using its scalar quotient and return the actual ideal in Ideals(Z). Co-develop Cardinals and Ideals@0, retaining actual isomorphism maps.

## Version 1

Finite integral presentations, including mixed free and torsion modules: rank, annihilator, torsion, actual normalized invariant-factor ideals, cardinality, actual Smith isomorphisms and selected comparison of endomorphisms. The polynomial module and derivative kernel use the same invariant functors when admitted. Neither a countable carrier nor a rank determines the annihilator or an isomorphism.

## Version 2

Extend the invariant functors and their actual comparisons to the selected polynomial-coefficient presentations, including the Fitting ideals and local rank observations of #9. Preserve every original selected research invariant and actual isomorphism/decomposition map, using the elementary integral comparison already required at @1.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
