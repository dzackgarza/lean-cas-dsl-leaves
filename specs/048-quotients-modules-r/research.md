# Quotients of fixed-ring modules: native implementation research

Reuse Sage native module quotients and submodules on the selected parent and relation submodule (existing sage_modules quotient/rank routines). Obtain actual quotient projection and induced map in the engine representation; verify orientation and equations, not dimension alone. Other scalar domains require their actual admitted presentations.

For the researched concrete engines and their sources, consult [Sets research](../001-sets/research.md), [Rings research](../020-rings/research.md) and [Modules research](../025-modules-r/research.md) for the relevant carriers and parameters. Use the native API for the selected port after its exact formal signature is released. These are source-based choices, not a claim that the new interfaces have been executed.

## Version-specific implementation choices

### Version 0

Use the native implementation and retained interface described above for the supported Version 0 domain.

### Version 1

Use native Sage module quotients and integer relation matrices, preserving actual projection and transforms and their comparison maps. For selected polynomial quotient maps retain their coefficient structure and actual relation submodule.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

The kernel relation of p identifies m,m′ iff m−m′∈ker p, giving the quotient comparison. A map of quotients exists precisely when a sends the first relation submodule into the second, and the formula [m]↦[a(m)] gives its unique descent. Applying the same universal property twice proves the third isomorphism theorem. A vector-space basis lifts along an epi and defines a splitting; the choice need not be natural. See FOUNDATIONS §§54,73–78.
