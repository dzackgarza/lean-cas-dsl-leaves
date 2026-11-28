# Modules R implementation research

## Native computational implementation

Reuse Sage's native free modules and exact matrices over the selected coefficient parent. [sage_modules.py](../../backends/sage_modules.py) calls `FreeModule`, `rank`, `cardinality`, row spaces and quotients; [sage_symbolic.py](../../backends/sage_symbolic.py) calls native spans/bases and polynomial/matrix computations. See [Sage reference manual](https://doc.sagemath.org/html/en/reference/). Reuse Sage/FLINT for the required exact arithmetic and matrices. [Sagebrush](https://sagebrush.space/) ([engine source](https://github.com/sagemathinc/sagebrush)) and [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) are candidates for native exact matrix operations when their domains and defining-map outputs match; their complete module interfaces have not been evaluated. A matrix alone is not the selected module map: retain actual source, target, coefficient parent and chosen representation.

Existing manifest: 4 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/sage_modules.py`](../../backends/sage_modules.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Existing Sage/FLINT exact module and matrix routines via typed adapters.

### Version 1

Use the native Sage polynomial module/coefficient and derivative maps on Q[x], and Sage exact integer matrices, free-module submodules and finitely presented quotients with their defining maps. For integral normal forms use native transforms where needed; no reconstruction from abstract invariant factors alone. Compare broader polynomial-module engines such as Singular, Macaulay2 and Oscar against the actual map/quotient ports before introducing another engine.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
