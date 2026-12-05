# core groups — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX03 actual cyclic-quotient automorphisms, conjugation/identity/compositions and selected Aut–units(End) action. Requires Groups@0, Monoids@0.

**Selected computation.** Reuse GAP AutomorphismGroup and actual group homomorphisms, conjugate by the supplied forward/inverse mapping; preserve generator images. For the cyclic quotient specialization use the selected unit action (gap_groups.py), not automorphism-group order. GAP ch.40 includes automorphism groups and map transport.

## Version 1

**Required use and dependencies.** #8 original lattice group research: O, subgroup O⁺, discriminant action and conjugation on actual selected group; this interface consumes groups from IntegralLattice@2.

**Selected computation.** Use GAP group hom, actual matrix-group generators, Image/Kernel/PreImage and selected map action. Do not compute full indefinite orthogonal group via generic finite automorphism enumeration. Use existing sage-extensions lattice group provider and its selected arithmetic algorithms; see lattice research. General group invariant classifications are not imposed by the original finite group examples.

## Choice of native realization

An automorphism or conjugation action is an actual homomorphism of the selected group, not a group-size observation. Reuse the native group representation and its selected inverse/maps. The concrete alternative implementations, input domains, native results and selection are compared in [013-groups research](../013-groups/research.md#comparative-selection-group-objects-maps-and-actions); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
