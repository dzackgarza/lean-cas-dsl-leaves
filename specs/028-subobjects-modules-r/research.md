# Subobjects Modules R implementation research

## Native computational implementation

Use existing Sage exact kernel/image/submodule and factorization routines on the actual selected module, following [module implementation research](../025-modules-r/research.md). The source matrix/arrow determines the native inclusion and mediator; encode them as part of the result. Existing rank calls in [sage_modules.py](../../backends/sage_modules.py) do not establish these subobject operations. Select the precise native API after checking the declared domains and dependent map outputs.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing exact kernel/image operations, retaining inclusions and mediators.

### Version 1

Use native Sage submodule and integer matrix normal-form routines and the exact polynomial constants inclusion. Return the actual selected submodule and embedding, not merely an ambient dimension or basis without its map.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

For submodules S,T of M, a point is in the pullback iff it is in both, and im(S⊕T→M)=S+T by the addition map. The map/comap adjunction is the quantified membership equivalence. A linear relation among a_s is a point of the kernel of the free extension, proving the independence criterion. Over a field basis extension gives a direct complement; over a domain the fraction-field span condition is equivalent to saturation by clearing finitely many denominators. These prove the selected classical comparisons.
