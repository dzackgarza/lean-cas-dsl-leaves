# Semirings implementation research

## Native computational implementation

Use native exact addition, multiplication, zero, one and powers of the selected Sage parent. [sage_symbolic.py](../../backends/sage_symbolic.py) provides existing exact parent/element operations; [ring implementation research](../020-rings/research.md) records the arithmetic-engine choices. The semiring's admitted domain and its multiplicative/additive actions belong to lean-categories. Verify the actual numeral and operation ports rather than infer them from the existence of a ring backend.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The unique map from ℕ is determined by preservation of zero, one and addition; multiplication follows from distributivity. Quotient by a compatible congruence descends both operations. Equality of images of a semiring hom is always a congruence, but the zero fibre alone need not determine it (e.g. ℕ→Boolean semiring mapping every positive integer to one has trivial zero fibre but is noninjective).
