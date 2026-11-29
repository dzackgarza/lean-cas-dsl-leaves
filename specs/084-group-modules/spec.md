# Modules with group action

Category family: `Fun(BG,Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`group-modules-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/group-modules-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic module action and fixed/quotient construction; depends on finite group actions, Bialg(R), Modules@1.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object is a functor BG→Mod_R; map is an equivariant linear map. Evaluate the action, compose maps, restrict along a group hom, and retain the comparison with a module over R[G] via the actual monoid algebra. | FOUNDATIONS action and monoid algebra adjunction; ordinary action category. |
| @0 | Invariant module is the limit of the action, with inclusion of the common kernels of g−id. Coinvariant module is its colimit, with quotient by the sum of images of g−id. Trivial action has the actual adjunctions coinvariants⊣Triv⊣invariants. Compute induced maps on both. | Actual module-arrow universal properties and augmentation map of group algebra. |
| @0 | Finite sums and tensor of R-linear actions use the componentwise and diagonal actions respectively over commutative R; retain the actual underlying module and action comparisons. | Bialgebra comultiplication and actual tensor/diagonal action. |

## Version 0

Finite groups acting on admitted finite free and finite integral presented modules, with supplied exact generator-image action and relation compatibility. Use actual finite action maps, not generic representation classification.
