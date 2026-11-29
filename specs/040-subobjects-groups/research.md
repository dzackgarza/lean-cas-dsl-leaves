# subobjects groups — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** B0 Alt(3), sign kernel, trivial/full subgroup, abelianity; RX03 selected subgroup/action maps. Requires Groups@0 and Arrows(Groups)@0.

**Selected computation.** Use GAP AlternatingGroup(n), Kernel, Subgroup, IsSubgroup, Size, IsAbelian and actual inclusion from native subgroup generators; compare in the selected ambient, retain actual group hom. The cardinality functor uses this subgroup's carrier.

## Version 1

**Required use and dependencies.** #8 isotropic discriminant subgroups, stabilizer/centralizer, transporter and cosets under actual specified O, O⁺ and restricted groups. Depends on IntegralLattice@2, Groups/Arrows(Groups)@1.

**Selected computation.** Use GAP Subgroup, Intersection, Normalizer, Centralizer, Stabilizer, Orbit, Orbits, RepresentativeAction, RightCosets/DoubleCosets on the admitted finite action groups; use actual group maps Image/PreImage and retain chosen representative and inclusion. For finite discriminant subgroup loci combine the native finite subgroup enumeration with the actual bilinear/quadratic predicate. For arithmetic infinite matrix groups reuse Sage Extensions lattice_morphisms.py/lattice_centralizers.py and predicate_subgroups.py selected stabilizer/orbit implementations, not generic finite enumeration. The original Dawes/Sterk restricted groups require actual source-specific group definitions and induced homomorphisms; orbit counts alone do not determine their action.

## Choice of native realization

The subgroup is selected in the actual ambient group; stabilizer, transporter and coset calculations use that native ambient/action and actual embedding. For indefinite arithmetic actions use the actual lattice algorithm (IntegralLattice research), not finite-group enumeration. The concrete alternative implementations, input domains, native results and selection are compared in [013-groups research](../013-groups/research.md#comparative-selection-group-objects-maps-and-actions); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
