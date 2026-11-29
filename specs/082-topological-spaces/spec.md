# Topological spaces

Category family: `Top`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

Basic Sage Topological construction. Depends on Sets@1, BooleanAlgebras, Subobjects and Quotients(Sets).

**Concrete native-source demand.** [test_topological_spaces.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/topology/test_topological_spaces.sage) and the independent [finite-topology-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-topology-v0.cas): The actual two-point carrier has two different topologies, and one identity direction is continuous.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object (X,τ) has selected topology; continuous f preserves opens by inverse image. Evaluate the open-subset predicate, interior and closure, and forget to Sets. | Actual TopCat and selected topology classifier in FOUNDATIONS. |
| @0 | Subspace along mono has restricted topology; quotient along epi q has U open iff q⁻¹(U) open. Finite products and coproducts use initial/final topologies and actual maps with mediators. | Ordinary topological universal properties. |
| @0 | Discrete⊣Forget⊣Indiscrete, with actual unit/counit and map action. The resulting homotopy type is a different mathematical observation when requested. | Actual adjunction and realization comparison. |

## Version 0

Finite spaces with selected finite topology and actual continuous maps; discrete and indiscrete spaces, subspaces, finite product and quotient topology. No general analytic topology solver.
