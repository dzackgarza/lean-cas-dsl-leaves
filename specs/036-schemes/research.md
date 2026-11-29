# Schemes implementation research

## Native computational implementation

The declared Spec construction and its contravariant morphism action are mathematical interfaces, not a need for a new scheme ontology. For computational affine operations, reuse existing Sage/Singular or [Macaulay2](https://macaulay2.com/) algebraic-geometry routines over the actual selected coordinate rings; see [ring implementation research](../020-rings/research.md). The existing manifest has no scheme provider. Select the exact native affine computation and returned map only from an actual declared computational obligation; formal placements use the kernel's formal path.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Formal admission when supplied; real declared affine computations use existing algebraic-geometry engines.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

### Version 1

Compute in affine coordinate rings using the actual quotient/localization/pushout maps. Reuse polynomial-ideal implementations for the admitted coefficient domains; the contravariant comparison is formal.

## Mathematical basis of the API

For affines, Spec reverses ring arrows and the affine anti-equivalence identifies scheme mapping spaces with the opposite ring mapping objects in the classical realization. Ring quotients give closed immersions; localizations at powers of f give basic open immersions. The coproduct universal property of A⊗_R B gives the displayed fibre-product comparison by reversing arrows. See [Stacks Project, Schemes](https://stacks.math.columbia.edu/tag/01I1), FOUNDATIONS §§30–33 and derived convention 64.16. Only the affine presentation domain is required here; arbitrary scheme points and general nonaffine morphism computation are not implied by a coordinate-ring encoding.
