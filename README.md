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

- **Versioned categories:** establish the mathematical prerequisites at
  lean-categories, then implement the category's declared computational
  interface. Develop the common kernel and real leaves concurrently.
- **Typed implementation:** use Rust for new adapters and established native
  libraries or engine bindings for computations. Existing providers can use
  any language, including SageMath and SymPy. No new Python glue.
- **Protocol:** register declared operation/input-form ports in
  [leaves.json](leaves.json); speak the released protocol through the
  contract owner's bindings. No private dialect or copied SDK.
- **Independent acceptance:** test the actual computational ports and
  returned data here. Do not import kernel source or its acceptance corpus;
  leaf outputs do not establish mathematical truth.

The existing adapters are deployed in the shared research environment.
Their current implementation languages are not requirements for future leaves.
