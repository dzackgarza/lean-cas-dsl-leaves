# arrows groups — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** B0 groups.kernel.sign_card, trivial_card, identity_card; RX03 actual group maps and automorphisms. Requires Groups@0 and Subobjects(Groups)@0.

**Selected computation.** Reuse gap_groups.py with GAP GroupHomomorphismByImages, Kernel, Source, Range, Image and IsInjective/IsSurjective. Keep the actual kernel subgroup, its inclusion into source, and induced square from the actual group maps. A sign hom is not replaced by a scalar count. [GAP ch.40](https://docs.gap-system.org/doc/ref/chap40.html) documents maps and their preimages.

## Version 1

**Required use and dependencies.** #8 action on finite discriminant module, image and discriminant kernel, quotient and lifting.

**Selected computation.** GAP Image, Kernel, NaturalHomomorphismByNormalSubgroup, PreImagesRepresentative on the actual supported group map; induced comparison G/ker→im from generator images and its inverse via actual lifts. On integral infinite groups use the existing selected Sage Extensions group-action map and its finite image or admitted algorithms; GAP general kernel requires a suitable presentation/word decomposition (ch.40.3). Retain actual domain and codomain and subgroup restriction.

## Choice of native realization

Kernel/image inclusions, quotient maps and lift representatives are the actual selected group maps. Preserve the GAP/Oscar representation already chosen by the group/action computation. The concrete alternative implementations, input domains, native results and selection are compared in [013-groups research](../013-groups/research.md#comparative-selection-group-objects-maps-and-actions); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
