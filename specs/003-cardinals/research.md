# Cardinals implementation research

## Native computational implementation

Sage/passagemath supply arbitrary-precision integer cardinalities through `cardinality()`; use the actual selected finite value. [Sets engine comparison](../001-sets/research.md#comparative-engine-selection) includes exact cardinality of a power set with 100 atoms, without enumeration, and infinite/empty product checks. [sage_backend.py](../../backends/sage_backend.py) and [sage_set_limits.py](../../backends/sage_set_limits.py) already distinguish supported countable domains and translate the engine's infinity marker. [gap_backend.py](../../backends/gap_backend.py) uses existing GAP size computations. The contract must carry the declared cardinal, not treat every infinite carrier as countable. Keep exact finite integers and the declared infinite cardinal form.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Use arbitrary-precision Sage integers for finite cardinal data and native exact integer exponentiation at the declared finite-cardinal power map, with 0^0=1. This represents the chosen finite cardinals, not a surrogate infinite cardinal arithmetic system.

### Version 1

Exact finite/aleph-zero representation.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

Finite powers of countable sets are countable; countable products of two-or-more choices have continuum cardinal for constant finite/countably infinite base, by bounding between 2^ℵ₀ and (2^ℵ₀)^ℵ₀=2^ℵ₀. This is cardinal arithmetic, not a total projection to naturals. See Mathlib SetTheory/Cardinal/{Defs,Order,Arithmetic}.
