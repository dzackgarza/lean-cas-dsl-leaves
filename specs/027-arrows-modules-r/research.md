# arrows modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

Compute the image-to-kernel factor using the selected native mono maps and their existing lift/factor operations, not equality of the native submodule objects. The factor is unique since the kernel inclusion is monic; it is invertible exactly when the two monos represent the same subobject class. Its cokernel supplies homology with its actual quotient and induced maps. Preserve the two selected inclusions and inverse comparisons at every extended domain.

**Required use and dependencies.** linear_algebra.cas, spike W04–W09 and RX08, ideal rank comparison: actual kernel/image and induced maps; determinant and rank comparisons consume image domain. Depends on Modules@0, Subobjects/Quotients@0.

**Selected computation.** Use the native linear-map kernel/image (or exact right_kernel/column_space at its coordinate comparison), and native quotient N/im(f), M/ker(f). Keep actual inclusions and projections; form coimage→image by f on cosets with the actual inverse by a preimage lift. Induced square uses restriction of a,b and descent through the quotient. The native finite cardinal of the image gives rank; no separate integer rank operation.

## Version 1

**Required use and dependencies.** Ordinary finite integral presentation arrow calculus and short complexes, with actual relation/quotient and comparison maps. Also the independently admitted ℚ-linear polynomial derivative kernel, and the original lattice discriminant maps.

**Selected computation.** Polynomial derivative kernel is the constants inclusion under the selected QQ[x] linearity; use native polynomial derivative/integral for coordinates, with that formal comparison. For integral maps use Sage FGP_Module hom/kernel/image/lift and existing Sage Extensions cokernel_morphism/projection; retain actual relation module and maps. For the polynomial derivative use the actual QQ-linear constants map, not a polynomial-coefficient presentation; those presentations belong to @2.

The complete ordinary integral presentation arrow calculus is introduced here, including short-complex cycles/boundaries and their quotient; use the actual finite integral relation maps and native lift routines. @2 extends the coefficient/derived domains, not these basic constructions.

## Version 2

**Required use and dependencies.** The later admitted polynomial-coefficient relation/arrow operations and original #7/#9 derived Tor/Ext and homology continuations, using the elementary integral short-complex interface at @1.

**Selected computation.** Use actual finite complex differentials from free_resolution(steps) (Sage Extensions [presentation source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py)), kernel, image, cokernel and descent. Homology is ker(g)/im(f) with both selected relation and projection maps. For integral and admitted exact polynomial presentations reuse the existing Sage Extensions resolution and actual kernel/quotient calculus, including its Singular-backed syzygy operations (Modules@2). Macaulay2 and Oscar have real native chain-complex/resolution alternatives; the comparison in Modules research explains why not duplicate the existing presentation interface.

## Choice of native realization

The arrow kernel, image, quotient and homology maps are the actual presentation inclusions/projections and lift data; the source-backed comparison includes the native Singular-backed kernel and free-resolution operations. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
