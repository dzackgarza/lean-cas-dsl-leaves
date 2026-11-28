# Core Sets implementation research

## Native computational implementation

The selected concrete interface uses Sage `FiniteSetMaps(A,B).from_dict(graph)` with the actual labeled domains and codomains; retain both maps of a selected bijection. The installed Sage and modular passagemath probes in [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) accepted labeled maps. Sage also passed application, composition through a native finite-map constructor and inverse application. `SetMorphism` coercion on raw string sets failed, so use the finite-map interface rather than that coercion. The existing [finite reversal adapter](../../backends/sage_fin_rev.py) uses a Sage permutation. Use actual bijections, not a replacement computed from equal cardinalities. The later direct-image and whole functor-action interfaces still need execution against the published declarations.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use native Sage `FiniteSetMaps` on the actual labeled domains; retain the selected bijection and inverse.

### Version 1

Reuse Sage map and permutation implementations and retain actual inverse maps.
