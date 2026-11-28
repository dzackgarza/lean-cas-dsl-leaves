# Schemes implementation research

## Native computational implementation

The declared Spec construction and its contravariant morphism action are mathematical interfaces, not a need for a new scheme ontology. For computational affine operations, reuse existing Sage/Singular or [Macaulay2](https://macaulay2.com/) algebraic-geometry routines over the actual selected coordinate rings; see [ring implementation research](../020-rings/research.md). The existing manifest has no scheme provider. Select the exact native affine computation and returned map only from an actual declared computational obligation; formal placements use the kernel's formal path.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Formal admission when supplied; real declared affine computations use existing algebraic-geometry engines.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
