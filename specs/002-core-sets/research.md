# Core Sets implementation research

## Native computational implementation

The selected concrete interface uses Sage `FiniteSetMaps(A,B).from_dict(graph)` with the actual labeled domains and codomains; retain both maps of a selected bijection. The installed Sage and modular passagemath probes in [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) accepted labeled maps. Sage also passed application, composition through a native finite-map constructor and inverse application. `SetMorphism` coercion on raw string sets failed, so use the finite-map interface rather than that coercion. The existing [finite reversal adapter](../../backends/sage_fin_rev.py) uses a Sage permutation. Use actual bijections, not a replacement computed from equal cardinalities. The later direct-image and whole functor-action interfaces still need execution against the published declarations.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native Sage `FiniteSetMaps` on the actual labeled domains; retain the selected bijection and inverse.

### Version 1

Reuse Sage map and permutation implementations and retain actual inverse maps.

### Version 2

Retain the actual named native parents and their admitted bijections; reuse Sets@2/3 and native cardinality on finite extents. Countability of rational polynomial/vector domains is supplied by the formal mathematical result, not an attempt to enumerate them.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Two bijections Fin(n)→X differ by the unique permutation e⁻¹e′. Units of End(X) are precisely invertible maps by the two inverse equations. FOUNDATIONS Definitions 2.4–2.5 and 48.2 and the presentation-space addendum identify these choices; use the actual isomorphisms.
