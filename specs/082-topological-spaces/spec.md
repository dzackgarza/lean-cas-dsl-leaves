# Topological spaces

Category family: `Top`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

Basic Sage Topological construction. Co-develop with Sets@1, the finite subset/predicate interfaces, BooleanAlgebras@0 and Quotients(Sets)@0. No metric, ordered scalar or analytic dependency.

**Concrete native-source demand.** [test_topological_spaces.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/topology/test_topological_spaces.sage) and the independent [finite-topology-maps-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-topology-maps-v0.cas): the same carrier has distinct topologies, only one direction of the identity is continuous, and actual product and coequalizer maps remain usable. The original combined topology/metric fixture remains due at MetricSpaces@0.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object (X,τ) has a selected exact family τ of subsets of X containing ∅ and X and closed under binary union and intersection on the finite domain. Reject a family violating these conditions, rather than generating a topology from it. Continuous f has the specified endpoints and preserves opens by inverse image; admit an arbitrary supplied map only after establishing continuity. Evaluate the open-subset predicate, interior and closure, and forget to Sets. | Actual TopCat and selected topology classifier in FOUNDATIONS. |
| @0 | Subspace along a selected set mono j:J→U(T) has exactly the distinct inverse images of the open subsets of T, with continuous inclusion over j. Retain the unique continuous lift of any h:W→T whose underlying map factors through j (initial topology); the domain J need not already have a topology. Quotient along epi q has U open iff q⁻¹(U) open. Finite products and coproducts use initial/final topologies; coequalizers use the selected set coequalizer with the final topology. Return actual continuous defining maps and unique continuous mediators, with the chosen carrier comparison. No independent topological quotient algorithm. | Ordinary topological universal properties. |
| @0 | Discrete⊣Forget⊣Indiscrete, with actual unit/counit and map action. The unit of Discrete⊣Forget and counit of Forget⊣Indiscrete are the carrier identities at the selected sets; the other components are continuous carrier identities with their actual topological endpoints. The homotopy type is a different mathematical observation, not a prerequisite here. | Actual adjunction and realization comparison. |

## Version 0

Finite spaces with selected finite topology and actual continuous maps; discrete and indiscrete spaces, subspaces, finite product and quotient topology. Finite coproducts and coequalizers with actual continuous legs and factors are included. The relabeled three-point-chain control in finite-topology-maps-v0.cas requires the actual inclusion, exact opens and both factors, including a nonidentity factor. Repair the native open-family and subspace implementations as specified in [research](research.md#initial-topology-and-native-repair); use the ordinary selected set maps. The same fixture tests the coproduct and both adjunctions. No general analytic topology solver.
