# Hausdorff Topological Commutative Monoids implementation research

## Native computational implementation

Use existing Sage or SymPy series/symbolic summation routines at the actual declared domains, not a new summation engine. [sage_symbolic.py](../../backends/sage_symbolic.py) has existing binder and limit calls; the required summability evidence, topology and successor-series interface are owned by the mathematical declarations. Use native exact series/coefficient operations as appropriate (see [ring implementation research](../020-rings/research.md)). The existing manifest does not establish this category's summability/action interfaces; determine the exact engine calls from the accepted port signatures and preserve the supplied evidence.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing symbolic/formal series machinery.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
