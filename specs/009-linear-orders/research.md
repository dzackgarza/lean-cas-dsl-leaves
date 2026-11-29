# Linear Orders implementation research

## Native computational implementation

Use Sage's existing finite ordered parents/posets, with the actual supplied order, rather than sorting by an implementation-dependent key. Reuse the [partial-order interface research](../008-partial-orders/research.md) and the native finite-map handling. Verify both ordinary and reverse selected presentations and their maps; the current manifest does not establish a linear-order implementation.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Sage finite ordered domains with their actual selected order.

### Version 1

Use Sage ZZ, QQ and AA comparison for their admitted exact ordered values, including approximation error-bound checks. Preserve actual order and its selected forgetful action.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

For a finite linear order, the cardinal of each strict lower set increases by one between consecutive points, enumerating 0,…,n−1. It gives the unique order isomorphism to Fin(n). Floor/ceiling uniqueness is immediate from the defining inequalities. These are observations of the actual order structure.
