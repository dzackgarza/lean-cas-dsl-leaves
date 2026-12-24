# Metric spaces

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `MetricSpaces`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`finite-topology-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-topology-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

The original combined fixture is retained. The independent [finite-metric-maps-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-metric-maps-v0.cas) distinguishes two distances on the same finite carrier with the same induced topology; it requires actual contraction, max-product mediator, selected subspace restriction and factor, equalizer and pullback, nullary product, embedding/isometry distinctions and forgetful map action. Co-develop Sets@1, finite subset/predicate interfaces, Top@0, [LinearOrders@1](../009-linear-orders/spec.md#version-1) and the exact real-point operations of [Fields@2](../023-fields/spec.md#version-2) (with their typed scalar prerequisites). This is not a dependency on arbitrary real computations or on completion of unrelated complex/symbolic workloads. NonnegativeReals is the selected subobject of the real line with its actual inclusion; an algebraic representation is not a different codomain.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A metric space has selected distance d:X×X→ℝ≥0. For an exact finite table require the stated domain and codomain, d(x,y)=0 iff x=y, d(x,y)=d(y,x), and d(x,z)≤d(x,y)+d(y,z) for all x,y,z. Reject an invalid table; no symmetrization, shortest-path closure or pseudometric quotient. The map is retained for evaluation and subsequent comparisons. | Actual metric classifier and selected distance. |
| @0 | A morphism in the nonexpansive category is a set map f between the selected endpoints satisfying d_Y(fx,fy)≤d_X(x,y) for every x,y. Decide this property on the admitted domain and construct the actual map only when it holds. Decide distance preservation on every pair for the supplied set map (isometric embedding, necessarily injective by separation). Decide isometry by additionally requiring surjectivity; its actual inverse is nonexpansive and distance-preserving. A bijective contraction need not be an isometry. Do not use continuity, equal cardinality or equal topology as admission. Identity, composition and the forgetful action retain the actual set maps. | Selected morphism family and its structural functors; other conventions require their actual category. |
| @0 | Subspace along a selected mono j:J→U(M) restricts the distance to d_M(jx,jy) on J and returns the isometric inclusion over j. A nonexpansive h into M has a unique nonexpansive factor precisely when its image lies in that of j. Reject noninjective j and absent factors. Retain the comparison of the induced topology with the topological subspace along j, with both inverse arrows and the inclusion equation. | Selected subspace and initial metric along a set mono. |
| @0 | Finite product has maximum component distances (zero on the singleton empty product). Retain the selected set product, nonexpansive projections, and unique nonexpansive pairing with the specified projections. | Ordinary max-metric product universal property, actual selected cone. |
| @0 | For parallel nonexpansive arrows use the selected set equalizer with the restricted metric of its source; for a cospan use the selected set pullback with the restricted max metric of its two source objects. Retain the actual legs, carrier comparison and unique nonexpansive factor for an admitted cone. Reject a factor not satisfying the cone equations. The empty subset is admitted with its unique empty metric. No separate native solver or additional leaf-specific cone interface. | Finite-limit creation on selected set cones with the specified metrics. |
| @0 | OpenBall(M,x,r) is the actual subset of the selected carrier with d(x,y)<r, for admitted nonnegative exact radii. The topology functor gives the induced metric topology and sends a nonexpansive arrow to the same underlying continuous map. On finite separating metrics the induced topology is discrete; distinct distances on the same carrier need not give distinct topologies. | Strict distance predicate, induced topology and its actual functor action; not a reverse reconstruction of a metric from its topology. |

## Version 0

Finite metric spaces with exact nonnegative rational/algebraic distances, including the discrete metric and admitted finite products, equalizers and pullbacks. Selected nonexpansive maps, isometric embeddings and isometries in the above sense. Execute both positive fixtures and the invalid triangle, expansive-map, noninjective-subspace, factor-outside-subspace and non-equalizing-factor negative cases linked from the kernel milestone. Admission must use the actual mathematical hypotheses at the formal owner; an undecided comparison is not a proof or a false result.
