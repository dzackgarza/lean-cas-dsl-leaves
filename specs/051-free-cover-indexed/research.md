# free cover indexed — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** ideal-generators-v0 free cover recovery, spans and actual generator presentations, spike W05/linear maps. Requires Modules@0, Subobjects@0, Ideals@0.

**Selected computation.** Native Sage FreeModule(R,n) with selected label/index comparison, hom by generator images, image and actual epi/mono factorization, native kernel and solution lift. Choose finite generator family from actual native image basis/ideal gens, retain the cover and target. For a compatible free lift through a selected epi, use native linear solve/lift of each generator; uniqueness of the descended map, not uniqueness of free lift. Reuse existing Sage Extensions free-cover/presentation implementation (see [presentation source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py)), not an independent free-cover algebra.

## Version 1

**Required use and dependencies.** #7 module_methods/misc and #9 finite relation presentations: relation kernel, lift and descent, chosen cover of torsion/free and polynomial module.

**Selected computation.** Use Sage Extensions selected cokernel_morphism/projection and free_resolution over integer domain; native FGP_Module hom by actual generator images. For later polynomial-coefficient presentations use the selected free covers and Singular-backed preimage/kernel of Modules@2. Preserve relation generators and actual selected free maps; free cover need not be a basis. No separate native category engine for indexed parameter fibre.

## Choice of native realization

A free-cover point retains its actual augmentation and relation map; the selected presentation/free-resolution operations already supply these data. A different matrix kernel alone cannot replace them. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
