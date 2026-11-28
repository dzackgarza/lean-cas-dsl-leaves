# Computational leaves of cas-dsl

This repository implements categories for the [categorical CAS kernel](https://github.com/dzackgarza/cas-dsl).
A leaf is a computational implementation of a category or parameterized
category family, not an operation or an engine. An executable may supply
multiple such implementations.

The [kernel constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) governs every implementation.
[lean-categories](https://github.com/dzackgarza/lean-categories) owns the
mathematics; [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts)
owns the published typed computational interface. This repository realizes
that interface, retaining complete dependent data and actual selected maps.
The kernel remains independent of every leaf's implementation.

## Adding a leaf

Choose an existing mathematical implementation of the accepted category
interface. Import its native API and the released contract binding, connect
the declared operations to the corresponding engine calls, and register the
category implementation in [leaves.json](leaves.json). Use the binding for
the data conversions, invocation and lifetime machinery it supplies. Retain
native engine objects and actual dependent results for later calls.

For example, the initial Sets implementation reuses the Sage adapters and
the native `Set(points)` and `S.cardinality()` calls. Products, coproducts,
power sets and maps extend that implementation through the corresponding
existing Sage routines. The leaf's language is chosen to suit its engine;
the public interface is independent of the language.

Develop category versions alongside the common Lean kernel. Exercise their
actual registered ports and complete results against the released interface.
The kernel consumer owns independent mathematical acceptance.

See [AGENTS.md](AGENTS.md) for the implementation procedure and
[CONTRIBUTING.md](CONTRIBUTING.md) for the repository policies.
