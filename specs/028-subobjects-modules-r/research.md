# subobjects modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

The native Submodule model supplies a canonical extent, but a selected mono carries its domain and map. In the selected over-M category two parallel factors agree by monicity. The class-level order is therefore the usual subobject poset, while distinct representatives retain their actual over-M isomorphisms. For rational @0 use id and −id over ℚ; integral comparisons extend at @1. Compute rank of the domain through the actual module functor; dimension agrees on vector spaces, not on general residue fibres.

**Required use and dependencies.** spike W04–W09 spans, redundancy, different planes, zero span and rational kernel; RX08 actual ordinary kernel restriction. Requires Modules@0 and selected underlying Subobjects(Sets).

**Selected computation.** Sage V.span(gens), subspace/submodule inclusion, basis_matrix(), native containment/equality and linear-system lift through generator matrix; compare submodules in the selected ambient, not their dimension or basis lists. Sum/intersection are native submodule operations at same ambient. Reuse sage_symbolic.py span implementation and actual linear map representations.

## Version 1

**Required use and dependencies.** The ordinary finite integral subobject and relation calculus, including 2ℤ, 3ℤ, intersection 6ℤ, torsion and invariant submodules, coinvariant relation, saturation and chosen splitting. Also the independently admitted ℚ-linear constants submodule and integral form/lattice restrictions.

**Selected computation.** Use actual polynomial constants inclusion and native Sage free integer submodules (HNF/Smith as needed with transforms). The polynomial constants inclusion is a QQ-linear map. For polynomial-coefficient presentations in the later domain use the selected Sage Extensions image and kernel inclusions described in Modules@2; never compare integral submodules only by rational spans. Saturation, when required by the later primitive embedding, is the native saturated submodule with actual inclusion and quotient, rather than integer rank alone.

For every admitted finite integral presentation, reuse the existing torsion_submodule, subobject_on, actual image/kernel and relation-lift operations from the [module comparison](../025-modules-r/research.md). Native integer matrix/Smith transformations retain actual inclusions and free-cover maps, not just invariant factors. The finite group invariant submodule uses the supplied action maps (common kernel); coinvariant relations use their images. These operations do not wait for a specialized lattice example.

## Version 2

**Required use and dependencies.** The later selected polynomial-coefficient submodule/cover extensions and actual original #7–#9 research continuations; ordinary integral subobjects and their chosen splitting are @1.

**Selected computation.** Use the existing Sage Extensions selected polynomial-presentation submodule and kernel/preimage maps (Modules@2), with actual coefficient cover, relation map and inclusion; its Singular std/lift/modulo/syz routines already supply the native computations on the admitted domain. Extend the same ordinary subobject and map/comap calculus; the integral operations, action kernels and coinvariant relations already use the selected integral pipeline at @1.

## Choice of native realization

The submodule result includes the actual inclusion into its ambient, not just its rank or a matrix with that many columns. Use the selected free/presented image and kernel objects; their normal-form kernels are compared at Modules. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
