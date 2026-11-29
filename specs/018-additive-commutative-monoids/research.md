# Additive Commutative Monoids implementation research

## Native computational implementation

Reuse the actual additive parent operation and zero from [AdditiveMonoids](../016-additive-monoids/research.md). Native sum routines of the existing engine are suitable for declared finite sums when their selected domain and zero agree. Wire the declared commutative structure and functor action; no new arithmetic engine is needed.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

For a free commutative monoid, order of letters is immaterial precisely because adjacent transpositions preserve products; multiplicity functions classify the quotient of finite words by permutations. The group completion relation makes pair addition and negation well-defined and gives the extension [a,b]↦f(a)−f(b), unique since all pairs are differences. This is the ordinary universal property, not an assumption that the unit is injective.
