# Modules Total category implementation

Category: `cat.modules_total`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catmodules_total) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [rx06-reindexing.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx06-reindexing.cas), [rx10-fixed-execution-question.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx10-fixed-execution-question.cas). Required closure: Actual q:ℤ→ZMod(n), restricted regular module, cartesian map and its actual application; [022-commutative-rings](../022-commutative-rings/spec.md)@0, [025-modules-r](../025-modules-r/spec.md)@0.

**@1.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Extension along the selected quotient/localization: tensor, comparison maps, unit and counit; [025-modules-r](../025-modules-r/spec.md)@2, [022-commutative-rings](../022-commutative-rings/spec.md)@3.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | TotalModules is the total of the selected module family: objects (R,M) with R∈Ob(Rings), M∈Ob(Mod_R). Projection:TotalModules⥤Rings sends (R,M)↦R and an actual total morphism to its base homomorphism q:R⟶S. Fibre inclusion is owned by Mod_R. | fun.modules.fibre_inclusion (source fibre); fun.modules.projection (source TotalModules). |
| @0 | Underlying:TotalModules⥤Sets and AdditiveGroup:TotalModules⥤AdditiveGroups act on actual total objects and morphisms, preserving the selected module and scalar map. | fun.modules.underlying, fun.modules.additive_group. Projection/underlying are explicit functors, not all structural edges. |
| @0 | For q:R⟶_Rings S, reindex(q):Mod_S⥤Mod_R is restriction of scalars. Its object action N↦q*N and map action h↦q*h retain q. The cartesian arrow (R,q*N)⟶_TotalModules(S,N) lies over q, with its actual mediators on the admitted commuting diagrams. | fun.modules.reindex; fib.modules and the actual fibration/cartesian data in Modules/CatalogueRegistration and IntegerResidueModules. Use the actual q and restricted map. |
| @0 | For total points (R,M),(S,N), a map over q:R→S is the actual R-linear map f:M→q^*N, equivalently the semilinear function satisfying f(rm)=q(r)f(m) and additivity. Compose maps over p:S→T by reindexing the second along q and using the selected composition comparison (p∘q)^*≅q^*p^*. The cartesian lift of N over q is (q,id_{q^*N}); retain the actual fibre-identification and unique factorization of maps over q. | FOUNDATIONS §§83–84; Modules/Total, actual restriction pseudofunctor. |
| @0 | For q and regular S, restriction q^*S acts by q; a ring map q gives a map of regular modules over q. Compute the base-ring and additive/carrier functor actions on actual semilinear maps, including comparison to the carrier of the restricted object. Coherent comparisons for identity and composite restrictions are induced by the actual actions, not arbitrary equality of ring labels. | FOUNDATIONS §§13.3,88; selected fibre/forget actions. |
| @0 | For selected commutative R→S, extension S⊗_R(-) and restriction form the actual adjunction. Retain the canonical map M→q^*q_!M and counit q_!q^*N→N; transpose actual semilinear maps in both directions. On finite free and admitted selected finite presentations compute extension of the relation maps along q. | ModulesOverRingsExt and ModulesTotal are distinct co/cartesian total categories; actual scalar change, not a carrier relabeling. |
| @1 | Extension q_!:Mod_R→Mod_S is left adjoint to restriction; for left modules q_!M=S⊗_R M using the (S,R)-bimodule S. Return extension, canonical map M→q^*q_!M, and counit q_!q^*N→N, s⊗n↦sn, with adjunction transposes. Extend the @0 finite-free calculation to the selected finitely presented integral modules and their actual relation maps. The cocartesian presentation of a semilinear map is q_!M→N; compare it with the cartesian presentation via this adjunction.  | FOUNDATIONS §§83,90,93–96. Derived extension in the stable model uses relative derived tensor, not ordinary right-exact extension substituted as an equivalence. |

## Version 0

Total family of modules over the selected scalar parents of Modules@0, with actual selected base-ring homomorphisms. Use fun.modules.fibre_inclusion, fun.modules.additive_group, fun.modules.underlying, fun.modules.projection and fun.modules.reindex, and the registered cartesian actions. The underlying and base projection are explicit functors, not arbitrary inheritance paths. Reindexing along q: Z -> Z/n restricts the actual regular module and its actual linear map, with scalar action r*x = q(r)*x. Return the selected cartesian arrow and its base q, not just a new carrier. Preserve full map equality and continued application.

## Version 1

Extend the scalar-change adjunction of @0 to all admitted finite integral presentations, with actual q, extension of relation maps, restriction, unit/counit and both transposes. Include ℤ→ℤ/2 and ℤ→ℚ, and the later admitted localization maps when their exact coefficient domain is supplied. These are elementary scalar-change interfaces; retain the original derived base-change requirements separately, using the actual relative derived tensor model.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
