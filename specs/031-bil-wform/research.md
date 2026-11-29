# Bil Wform implementation research

## Native computational implementation

Reuse Sage exact formed-module and matrix primitives. [sage_discriminant.py](../../backends/sage_discriminant.py) calls integer-matrix `elementary_divisors()` for discriminant cardinality and exposes a cokernel adapter; [sage_modules.py](../../backends/sage_modules.py) supplies exact rank/module routines. GAP's existing Smith-normal-form calls appear in [gap_groups.py](../../backends/gap_groups.py). See [module implementation research](../025-modules-r/research.md). [Sagebrush](https://sagebrush.space/) ([engine source](https://github.com/sagemathinc/sagebrush)) and [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) are additional exact matrix candidates if they supply the required transforms and maps. The existing discriminant adapter is specialized to declared root-A forms; complete the actual pairing, dual, quotient and mediator interface, retaining the source data instead of reconstructing a canonical form.

Existing manifest: 13 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py), [`backends/sage_discriminant.py`](../../backends/sage_discriminant.py), [`backends/sage_modules.py`](../../backends/sage_modules.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Existing Sage integral/rational formed-module and lattice routines, including actual maps.

### Version 1

Reuse Sage exact matrix dual, kernel and Smith/elementary-divisor computations, with actual basis and relation transforms needed for the dual/discriminant and cokernel maps. The existing root-A cardinality call does not by itself return the quotient or map.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

FOUNDATIONS 15.1–15.6 define forms by tensor pairing; currying gives the two maps and §18.2 gives their kernel/defect sequences. The two-sided component condition for a formed map is exactly its defining square. For the product, the projections and unique componentwise pairing follow from the product universal property in modules. For a cokernel, a map killing f must send any argument in im f to zero, so pairing compatibility forces its value map to kill the cross terms as well as im α. Conversely after quotienting by precisely these relations the pairing descends, proving the universal factorization. The actual formal owner must compare this construction to its existing chosen cokernel; no independent backend form quotient semantics.
