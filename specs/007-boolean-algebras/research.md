# Boolean Algebras implementation research

## Native computational implementation

Use native Sage set algebra on the selected power object. `union`, `intersection`, `difference` and `symmetric_difference` are the tested operations in [Sets engine comparison](../001-sets/research.md#comparative-engine-selection); a complement uses the supplied ambient object. [sage_power_set.py](../../backends/sage_power_set.py) already calls Sage `Subsets`. The Boolean-algebra action and actual selected ambient data must be wired through the declared interface.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage set operations on the actual power object.

### Version 1

Use Sage finite-subset algebra and SymPy set union/intersection/complement on the admitted symbolic representations, keeping the selected ambient. General Boolean algebra equality outside these forms is not supplied by native symbolic normalization.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Every nonzero element in a finite Boolean algebra has an atom below it by finiteness. If a is not the join of its atoms, its difference from their join is nonzero and has a further atom below it, contradiction. Distinct atoms have meet zero. This proves the finite representation with both maps. Inverse image preserves Boolean operations by the membership equivalences.
