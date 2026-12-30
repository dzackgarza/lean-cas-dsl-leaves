# Modules with group action

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Fun(BG,Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`group-modules-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/group-modules-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic action and fixed/quotient constructions co-develop finite Groups@0 and the ordinary Modules@0–1 arrow, subobject and quotient interfaces. The group algebra comparison uses the actual algebra and augmentation of Bialg(R)@0; the tensor continuation uses its diagonal/comultiplication. Neither full group-like recognition nor a formed-module interface is a prerequisite for the first fixed/quotient computation. Co-develop the finite-free scalar extension of ModulesTotal@0 for the first coefficient-change control; the presented extension uses ModulesTotal@1 on its admitted domain.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object is a functor BG→Mod_R; map is an equivariant linear map. Admit the supplied action homomorphism into coefficient-linear automorphisms on the actual module (identity, multiplication/relators, and inverses), and admit a supplied linear map only when it intertwines the actions on the generators. Evaluate and compose actual maps, restrict along a group hom on objects and arrows, and retain the comparison with a module over R[G] via the actual monoid algebra. | FOUNDATIONS action and monoid algebra adjunction; ordinary action category. |
| @0 | Invariant module is the limit of the action, with inclusion of the common kernels of g−id. Coinvariant module is its colimit, with quotient by the sum of images of g−id. Trivial action has the actual adjunctions coinvariants⊣Triv⊣invariants. For f:X→Y and selected i_X,i_Y,q_X,q_Y, retain the unique f^G and f_G with i_Y f^G=f i_X and f_G q_X=q_Y f. Include the universal factors of compatible maps, identity/composition and the adjunction unit/counit with actual inclusion/projection comparisons, including trivial actions. These are applications of the ordinary module diagram calculus, not new invariant algorithms. | Actual module-arrow universal properties and augmentation map of group algebra. |
| @0 | Finite sums and tensor of R-linear actions use the componentwise and diagonal actions respectively over commutative R. On the selected ordinary R-module tensor, ρ(g)=ρ_X(g)⊗ρ_Y(g); retain the pure tensor map and the actual equivariant lift of f⊗h on selected tensors, with its identity/composition laws. This is not tensor over R[G]. | Bialgebra comultiplication and actual tensor/diagonal action. |
| @0 | For a supplied commutative coefficient map q:R→S and fixed G, lift the ordinary extension⊣restriction adjunction pointwise to the action categories. Extend the underlying coefficient module, act by ExtendMap(q,ρ(g)), and extend equivariant maps through the same functor. Restriction retains the group action and restricts coefficients. Retain the actual underlying module comparisons, unit/counit and transposes; the extended fixed inclusion has a unique factor through the new invariant inclusion, not generally an inverse. | Ordinary ModulesTotal@0–1 and action transport, with actual adjunction lift. |

## Version 0

Finite groups acting on admitted finite free modules and all finitely presented integral modules, including torsion, with supplied exact generator-image action and relation compatibility. Use actual finite action maps, not generic representation classification. The independent fixture checks the integral permutation module and the sign action on ℤ/4 versus trivial action on ℤ/2, including the actual opposite invariant/coinvariant maps and adjunction round trips. The same fixture checks sign⊗sign and sign⊗trivial over ℤ, an actual negation tensor map, the transported action and doubling arrow along ℤ→𝔽₂, and the noninvertible invariant base-change factor. Use actual selected tensor and extension maps, not character or dimension alone. Reject the supplied non-action and the non-equivariant coefficient identity in the corresponding protected negative fixtures.
