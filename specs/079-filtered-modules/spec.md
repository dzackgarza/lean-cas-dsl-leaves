# Filtered modules

Category family: `Filtered(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`graded-filtered-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/graded-filtered-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic filtration, associated graded, and basis comparison. Depends on Modules, Subobjects/Quotients(Mod_R), GradedModules.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A filtration on M is an increasing selected family F_i↪M with actual structure maps F_i→F_j for i≤j. Morphisms preserve the filtration, with actual induced maps. Retain the filtration as a diagram, not a degree label on arbitrary points. | Actual filtered objects in the ordinary module category; use the higher diagram when its coherence is required. |
| @0 | Associated graded at integer i is F_i/F_{i−1} with projection and induced map; the graded object is the family of these quotients. A chosen splitting or compatible homogeneous basis gives a comparison of the underlying direct sum with M, not a canonical comparison for every filtration. | Actual quotient and GradedObject construction; original Sage Filtered construction. |
| @0 | For filtered algebra with F_iF_j⊆F_{i+j}, multiplication descends to gr(A)_i⊗gr(A)_j→gr(A)_{i+j}; unit in degree zero on the stated nonnegative filtration. For admitted finite filtered tensors retain convolution filtration and actual comparison maps. | Actual filtration multiplicativity and quotient descent; no general filtered-algebra recognition from basis labels. |

## Version 0

Finite increasing filtrations by selected submodules of finite-dimensional vector spaces and finite free modules with a selected compatible basis; on finite PID presentations use the already admitted inclusion and quotient domain for nonsplit flags. Admit ordinary quotient comparisons without assuming a splitting for arbitrary filtrations.
