# subobjects bilin module — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX08 and first RX-LIFT actual restricted formed subobject, inclusion and pairings. Requires BilinModule@0 and Subobjects(Mod_R)@0.

**Selected computation.** Use native module subobject and pull back the actual pairing along inclusion; reuse sage_bilinear_lift.py. Domain/inclusion functors retain actual formed map, not a newly inferred isomorphic object.

## Version 1

**Required use and dependencies.** RX-LIFT full successive restrictions and actual composed comparison.

**Selected computation.** Reuse native module map composition and pairing postcomposition/restriction from BilinModule@1 and Arrows@1. Preserve actual intermediate map and its inverse comparison; no same-rank reconstruction.

## Version 2

**Required use and dependencies.** #8 degenerate isotropic line, orthogonal complement, invariant sublattice, quotient and gluing maps.

**Selected computation.** Use Sage Extensions form/lattice subobject operations, adjoint kernels, actual restricted form and isotropic_reduction at selected inclusion. Retain actual inclusion and value parameters; use Modules@2 for integral quotient and relation. Do not collapse degenerate submodule into IntegralLattice.

## Choice of native realization

The restricted formed object retains its actual submodule inclusion and restricted pairing; use the same module/form presentation and comparison, with the specialized lattice operations when that is the admitted domain. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
