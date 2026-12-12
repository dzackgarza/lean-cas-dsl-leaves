# Computational leaves of cas-dsl

## Core-first execution order

Start with [089-core-transport-witnesses](specs/089-core-transport-witnesses/spec.md)
and its [concrete tasks](specs/089-core-transport-witnesses/tasks.md), together
with the generic kernel and the formal/contract owners. This minimal native
domain proves constructor-bearing public-API transport. All full category
versions below are scheduled after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
Each category must receive its own tasks.md at the following planning gate,
with exact version domains, native construction work, map/continuation work,
dependencies and release acceptance. These specification-stage requirements
do not assert that those task files already exist.

A functor obtains target-constructor inputs only by composing APIs guaranteed
on its source domain. Leaves provide primitive native operations; no ancestor
payload, remembered initializer, inheritance lookup, residual data packet or
forwarding method supplies transport. Actual selected objects, points and maps
are ordinary public results; scoped native handles own resources only.

The initial witness consumes the contract owner's planned sole
`cas-computation/3` binding, with direct primitive invocation and no v2
residual-method or raw-receiver fallback. Implement and test the compatible
candidate before freezing it; this plan does not claim a current v3 executable.

[Architecture map](ARCHITECTURE.md) — implemented subsystems, source references, diagrams and machine-readable model.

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
interface. Import its native API and the contract binding, following the [release order](CONTRIBUTING.md), connect
the declared operations to the corresponding engine calls, and register the
category implementation in [leaves.json](leaves.json). Use the binding for
the data conversions, invocation and lifetime machinery it supplies. Retain
native engine objects and actual dependent results for later calls.

Each leaf has its own [category specification and research](specs/README.md),
including its supported versions, formal prerequisites, native engine choices
and implementation interfaces. Select that category's feature when working
on it. The public interface is independent of the leaf's language.

Develop category versions alongside the common Lean kernel. Exercise their
actual registered ports and complete results against the typed interface under that release order.
The kernel consumer owns independent mathematical acceptance.

See [AGENTS.md](AGENTS.md) for the implementation procedure and
[CONTRIBUTING.md](CONTRIBUTING.md) for the repository policies.
