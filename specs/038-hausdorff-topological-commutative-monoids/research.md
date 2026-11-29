# Hausdorff Topological Commutative Monoids implementation research

## Native computational implementation

Use existing Sage or SymPy series/symbolic summation routines at the actual declared domains, not a new summation engine. [sage_symbolic.py](../../backends/sage_symbolic.py) has existing binder and limit calls; the required summability evidence, topology and successor-series interface are owned by the mathematical declarations. Use native exact series/coefficient operations as appropriate (see [ring implementation research](../020-rings/research.md)). The existing manifest does not establish this category's summability/action interfaces; determine the exact engine calls from the accepted port signatures and preserve the supplied evidence.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing symbolic/formal series machinery.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The finite-subset net is directed by inclusion. Hausdorffness implies uniqueness of its limit, and a continuous additive hom commutes with each finite sum and with limits. For a t-adic family with finite support modulo each power t^n, finite sums eventually stabilize in every truncation; the compatible coefficients define the unique formal series. This proves the stated sufficient domain and explains why the constant-one family is not summable on a nontrivial coefficient ring. The real/complex geometric-series result follows from finite geometric sums and r^n→0 for abs(r)<1.
