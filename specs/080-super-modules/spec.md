# Super modules and signed tensor

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Super(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`graded-filtered-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/graded-filtered-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic Sage Super and SignedTensorProducts construction classes; co-develop Graded(Mod_R)@0, the ordinary module tensor and AlgAss(R)@0. The parity-indexed module category needs neither an algebra object nor a later homological version. Exterior algebra maps use the existing free-module generator maps and quotient extension.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Super modules are ℤ/2-graded modules. A parity coarsening of a selected I-grading requires a selected monoid homomorphism I→ℤ/2; a grading alone is not a parity choice. Morphisms here are even (degree-preserving) linear maps; odd maps belong to the separate degree-one Hom component where admitted. Forget and degree evaluation retain actual maps. | Actual GradedObject for parity and selected morphism convention. |
| @0 | Tensor parity is addition in ℤ/2; symmetry is the actual even arrow M⊗N→N⊗M between the selected tensors, on homogeneous tensors (-1)^{ij} times the swap, extended over the selected summands. It is natural in even factor maps, involutive under reversing factors, and satisfies the symmetric monoidal coherence laws. In superalgebras signed tensor multiplication is (a⊗b)(c⊗d)=(-1)^{deg(b)deg(c)}ac⊗bd. Supercommutativity here is the commutative-algebra-object law in this symmetric monoidal category: xy=(-1)^{ij}yx. This implies 2x²=0 for odd x, not x²=0 over an arbitrary coefficient ring. The alternating refinement additionally requires odd squares to vanish; exterior algebras satisfy this by their defining quotient. Neither property creates a duplicate graded-algebra construction. | Actual symmetric monoidal structure with Koszul signs, not ordinary commutativity. |
| @0 | Evaluate signed products and symmetry by the actual homogeneous decompositions; even maps induce the actual tensor maps f⊗g, sending pure tensors to f(x)⊗g(y), preserving identities and composition and commuting with symmetry. Retain both degree projections and the selected parity, even if the native parent also has another grading. An ordinary linear map changing parity is not an even morphism. | GradedModules and actual tensor algebra. |

## Version 0

Finite free modules with selected even and odd components over the admitted commutative rings (including ℤ/2), finite free superalgebras with actual multiplication, and exterior algebra with parity grading. Retain the selected module/algebra tensor maps, not merely their dimensions or signed basis products. The independent graded-filtered-v0.cas exercises the actual symmetry between the rank-one and rank-two exterior algebra tensors, both inverse composites, its naturality under even exterior extensions, characteristic-two exterior products, and the actual parity-module tensor with a nonzero even projection of an odd-odd pure tensor. Reject the protected parity-changing map. Reuse graded admission for even maps; a native unsigned fallback or a native grading whose parity differs from the selected grading is not a realization of the signed algebra tensor. The native implementation must either use the actual parity on the native graded parent or compose the existing homogeneous-component, tensor-map and scalar operations on the admitted finite domain.
