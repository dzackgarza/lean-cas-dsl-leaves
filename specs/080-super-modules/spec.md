# Super modules and signed tensor

Category family: `Super(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

Basic Sage Super and SignedTensorProducts construction classes; depends on graded modules and tensor algebra.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Super modules are ℤ/2-graded modules. Morphisms here are even (degree-preserving) linear maps; odd maps belong to the separate degree-one Hom component where admitted. Forget and degree evaluation retain actual maps. | Actual GradedObject for parity and selected morphism convention. |
| @0 | Tensor parity is addition in ℤ/2; symmetry on homogeneous tensors is (-1)^{ij} times the swap. In superalgebras signed tensor multiplication is (a⊗b)(c⊗d)=(-1)^{deg(b)deg(c)}ac⊗bd. Supercommutativity is the signed-commutation classifier. | Actual symmetric monoidal structure with Koszul signs, not ordinary commutativity. |
| @0 | Evaluate signed products and symmetry by the actual homogeneous decompositions; graded maps induce tensor maps. Retain both degree projections and the selected parity. | GradedModules and actual tensor algebra. |

## Version 0

Finite free modules with selected even and odd components over the admitted commutative rings, finite free superalgebras with actual multiplication, and exterior algebra with parity grading.
