# Metric spaces

Category family: `MetricSpaces`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`finite-topology-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-topology-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic Sage Metric construction. Depends on Sets, LinearOrders, exact scalar domains and Top.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A metric space has distance d:X×X→ℝ≥0 with separation, symmetry and triangle inequality. In the nonexpansive category maps satisfy d_Y(fx,fy)≤d_X(x,y); isometric embeddings satisfy equality. Distinguish these from arbitrary continuous maps. | Actual metric classifier and selected morphism family; other conventions require their actual category. |
| @0 | Subspace along mono restricts distance; finite product has maximum component distances and singleton terminal for empty product. Open balls and induced topology use actual strict distance predicates. Projections/pairing satisfy nonexpansiveness by the max inequality. | Ordinary max metric and metric-to-topology functor. |

## Version 0

Finite metric spaces with exact nonnegative rational/algebraic distances, including the discrete metric and admitted finite products. Selected nonexpansive maps and actual isometries; formal owner specifies the morphism convention.
