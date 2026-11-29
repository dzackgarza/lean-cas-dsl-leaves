# Subobjects Sets implementation research

## Native computational implementation

Use native Sage subsets and finite maps, and retain the selected ambient set and inclusion. [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) establishes the relevant concrete set operations and labeled map interface. For images and predicate-defined subsets, reuse SymPy's [set API](https://docs.sympy.org/latest/modules/sets.html) at the admitted symbolic domains. The subobject's equality and map actions require its actual ambient and inclusion; they are not bare set equality. The subobject-specific interface has not yet been exercised.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage subsets with actual ambient identity and inclusion.

### Version 1

Reuse native finite sets and actual maps on named ambient parents, with FiniteSetMaps/direct image and native subset operations; retain the inclusion and ambient.

### Version 2

Reuse the symbolic domain representations of Sets@4/5, selected native membership/equality decisions and actual inclusion maps. Never infer infinite-set extensional equality from finite sampling.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

A map over X to a mono j exists exactly when the source image is contained in im(j), and is unique by monicity. This proves the meet, join and inclusion comparisons. The total mono-arrow category allows changing the ambient; it is not the fixed-ambient poset. FOUNDATIONS §§4,7,46.
