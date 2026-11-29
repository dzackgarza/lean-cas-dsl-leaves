# core modules r — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Ordinary finite free module core invariants, including actual Aut/End actions and selected inverse maps; linear_algebra.cas, spike/modules and the ideal-generator fixture. Depends on Modules@0, Ideals@0, Cardinals and Groups/Monoids.

**Selected computation.** Use Sage FreeModule.rank(), native cardinality, native finite residue annihilator via actual scalar-map kernel, rank converted to its finite cardinal. For finite linear map comparisons use native coordinate basis comparison; selected automorphism forward/inverse use actual hom and inverse matrices. End composition is actual linear-map composition, not group multiplication of arbitrary maps.

## Version 1

**Required use and dependencies.** Ordinary finite integral presentation invariants (rank, torsion, cardinality, annihilator, Smith isomorphism) and actual map comparisons; includes the original #7 mixed module and the lattice free/quotient domains, and the separately admitted polynomial module and derivative kernel.

**Selected computation.** Use Sage FGP_Module for actual integer quotient presentation and Sage Extensions [presentation source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py) for normalized relation maps and actual annihilator. For free rank use the free basis cardinal; for torsion quotient use the actual rank/cardinal distinction. Do not return determinant as a surrogate ideal or module.

The selected Smith presentation gives the free/torsion comparison and actual isomorphisms; existing Sage Extensions supplies the torsion and quotient maps and annihilator_of. A chosen isomorphism is obtained by composing the two actual presentation comparisons, not by equating invariant lists. The ordinary mixed integral domain is required here.

## Version 2

**Required use and dependencies.** The later polynomial-coefficient presentation invariant and Fitting/rank-locus computations of #9, with original research continuations; the elementary integral invariants and selected isomorphisms are @1.

**Selected computation.** Use native Smith presentation with actual comparison arrows, torsion_free_quotient_projection(), torsion_submodule(), annihilator_of and [fitting_ideal(index)](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py). The source implements Fitting via a selected finite relation matrix; for the selected polynomial presentation retain its actual coefficient ideal in the existing Sage Extensions fitting_ideal computation; see Modules@2 and Ideals@1 for the comparison with Oscar and Macaulay2. Fitting ideal is an ideal-valued result and the rank locus a geometric/subobject construction, not the output of matrix.rank. For iso selection compose the actual two presentation comparisons, not an invariant-list equality. Fitting ideals are required by the selected local-rank consumers, not general module classification.

## Choice of native realization

The actual rank/annihilator and torsion/fitting ideal constructions consume the same presentation and relation maps; the selected native Smith/presentation operations retain them. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
