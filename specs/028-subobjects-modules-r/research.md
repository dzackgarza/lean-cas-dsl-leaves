# subobjects modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** spike W04–W09 spans, redundancy, different planes, zero span and rational kernel; RX08 actual ordinary kernel restriction. Requires Modules@0 and selected underlying Subobjects(Sets).

**Selected computation.** Sage V.span(gens), subspace/submodule inclusion, basis_matrix(), native containment/equality and linear-system lift through generator matrix; compare submodules in the selected ambient, not their dimension or basis lists. Sum/intersection are native submodule operations at same ambient. Reuse sage_symbolic.py span implementation and actual linear map representations.

## Version 1

**Required use and dependencies.** differentials constants kernel and integral formed/lattice restrictions; requires Modules@1, Arrows(Mod_R)@1.

**Selected computation.** Use actual polynomial constants inclusion and native Sage free integer submodules (HNF/Smith as needed with transforms). For the polynomial presented domain use Oscar sub(M,V) returning inclusion; never compare integral submodules only by rational spans. Saturation, when required by the later primitive embedding, is the native saturated submodule with actual inclusion and quotient, rather than integer rank alone.

## Version 2

**Required use and dependencies.** #7 module_methods: 2Z,3Z, intersection 6Z, generated submodule and actual inclusion; torsion and invariant submodules and coinvariant relation.

**Selected computation.** Reuse Sage Extensions subobject_on(generators), torsion_submodule(), group-module invariants() and coinvariants() at the actual selected presentation. For swap, ker(g-id) gives the invariant line with its inclusion, image(g-id) gives the relation for coinvariants, not the orthogonal anti-invariant object. Use the exact integer maps and their actual quotient (Quotients@2).
