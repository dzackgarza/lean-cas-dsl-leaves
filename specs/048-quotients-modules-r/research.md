# quotients modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** linear_algebra.cas and spike W04/W09 actual coimage/image and quotient, RX08 module maps. Requires Modules/Arrows/Subobjects@0.

**Selected computation.** Use native Sage finite vector subspace quotient and actual projection, with source and relation submodule. A descendant sends class of v to class of f(v) when actual relation maps admit it. Native linear solve selects representative with actual fibre; no need to choose an unrelated complement.

## Version 1

**Required use and dependencies.** lattices.cas actual integral discriminant/Smith quotient, and polynomial derivative/constant submodule.

**Selected computation.** Use Sage FGP_Module actual V/W and lift, and Sage Extensions cokernel_projection()/cokernel_morphism() for selected presentations. For the later exact polynomial-coefficient presentations use the existing Sage Extensions quotient and relation maps (Modules@2), not another subquotient representation. Compute two directions of the comparison using actual relations, not only invariant factors.

Use the existing torsion_free_quotient_projection and actual coinvariant quotient in the selected presentation pipeline; retain the actual projection and relation map. For a free quotient, lift its chosen basis along the epi to obtain the selected section. The split comparison follows from the defining section and kernel equations. This is the ordinary finite integral domain; @2 extends the selected coefficient/derived domain.

## Version 2

**Required use and dependencies.** #7 mixed integral module, canonical torsion-free quotient, coinvariants, actual selected splitting and Tor/Ext homology.

**Selected computation.** Use native Sage Extensions torsion_free_quotient_projection, free_resolution, group-module coinvariants, and actual relation/quotient maps. Choose section of epi only on the stated split domain, using a chosen basis lift; do not identify torsion-free quotient with a chosen submodule. Preserve arbitrary selected quotient maps through later Hom/tensor computations.

## Choice of native realization

Quotient projections and lift fibres act on the original selected relation data. The existing presented-module operations return the actual maps; another normal-form representation would need the same comparison. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
