# arrows bilin module — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Ordinary finite free field formed-arrow calculus: actual restrictions, kernel and image/coimage, induced squares and mediator maps. Includes RX08 and first RX-LIFT; uses Modules@0 and BilinModule@0.

**Selected computation.** Use the selected actual underlying linear map and restriction pairing, module kernel/inclusion, and native coordinate solve for the factor. For a supplied compatible factor return the actual map Y→B′ satisfying both projection equations. Reuse sage_bilinear_lift.py native exact Sage linear-map routines, not its example-specific outputs.

For a fixed-value form-preserving map f, ker f lies in both radicals, since b(x,y)=c(fx,fy). Use native module kernel and image, descend b to M/ker f and restrict c to the image. The actual coimage-to-image isomorphism preserves these pairings by that equality; retain its two maps. This ordinary finite-free field case does not wait for #8.

## Version 1

**Required use and dependencies.** rx-lift-prescribed-stages.cas and rx-lift-source-comparison.cas: actual two stages, both maps of the cone-source comparison, composition and the unique nonzero second factor. Depends on BilinModule@1, Subobjects(BilinModule)@1 and actual functor action.

**Selected computation.** Use native compositions, selected pullback/restriction and inverse coordinate maps; value change acts on the actual pairing. The selected factorization h2 is obtained by solving the actual defining inclusion after transport of h1, preserving every intermediate source and map. Use the generic lift-composition equations in the spec, not an extra engine algorithm keyed to test IDs.

## Version 2

**Required use and dependencies.** #8 formed subobject, orthogonal and quotient maps, including degenerate subobject reduction.

**Selected computation.** Use existing Sage Extensions formed map/subobject machinery (form_modules.py, lattice_morphisms.py) and Modules@2 quotient descent, retaining the actual relation and resulting pairing. The kernel of a selected underlying linear map and its formed restriction are not an arbitrary categorical kernel of every form category.

## Choice of native realization

The demanded arrow constructions and their induced maps act on the actual module/form data from the selected presentation pipeline, including both source and target maps. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
