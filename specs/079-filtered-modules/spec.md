# Filtered modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Filtered(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`graded-filtered-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/graded-filtered-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic filtration, associated graded, and basis comparison. Co-develop Modules@0–1, Subobjects/Quotients(Mod_R)@0–1 and Graded(Mod_R)@0, including its presented integral pieces.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A filtration on M is an increasing selected family F_i↪M with actual structure maps F_i→F_j for i≤j. A morphism f:M→N has the actual restrictions f_i:F_i→G_i with j_G,i f_i = f j_F,i, and they commute with transition inclusions. Admit exactly when these factorizations exist. A finite supplied flag is indexed by integers with zero below and the last selected submodule above (the ambient module for an exhaustive flag); fill omitted internal degrees by the preceding term. Retain the filtration as a diagram, not a degree label on arbitrary points. | Actual filtered objects in the ordinary module category; use the higher diagram when its coherence is required. |
| @0 | Associated graded at integer i is the cokernel of the actual inclusion F_{i−1}→F_i, with projection q_i:F_i→Q_i. The graded object is the family of these selected quotients, including torsion pieces. The induced component bar(f)_i is the unique map Q_i→Q′_i with bar(f)_i q_i = q′_i f_i. Identity and composition follow by uniqueness of descent; retain the full graded arrow and use its degree-evaluation action, not a reconstructed invariant. A chosen splitting or compatible homogeneous basis gives a comparison of the underlying direct sum with the top filtration term (with M in the exhaustive case), not a canonical comparison for every filtration. | Actual quotient and GradedObject construction; original Sage Filtered construction. |
| @0 | For filtered algebra with F_iF_j⊆F_{i+j}, multiplication descends to gr(A)_i⊗gr(A)_j→gr(A)_{i+j}; unit in degree zero on the stated nonnegative filtration. For admitted finite filtered tensors, H_k=Σ_{i+j≤k} im(F_i⊗G_j→M⊗N) in the selected ambient tensor, including nonexhaustive flags. Retain the actual inclusions and restricted tensor map actions. The canonical comparison gr(F)⊗gr(G)→gr(H) sends [x]⊗[y] to [x⊗y], is degreewise surjective and natural, and need not be injective. Invert only with admitted isomorphism data; selected flags split in their ambient modules (including the top-term complement when nonexhaustive) supply such a comparison. | Actual filtration multiplicativity and quotient descent; no general filtered-algebra recognition from basis labels. |

## Version 0

Finite increasing filtrations by selected submodules of
finite-dimensional vector spaces and finitely presented integral modules,
including finite free ambients without compatible bases and nonsplit
flags. Use the actual ordinary inclusion and quotient interfaces; a
selected split-frame comparison is only available when supplied and
admitted. In particular 2ℤ⊂ℤ and 4ℤ⊂ℤ have degree-one quotients ℤ/2
and ℤ/4. Doubling is filtered from the former to the latter, and the
identity is filtered in the reverse direction but not in the forward
direction. Their induced degree-one maps and composites are required
by graded-filtered-v0.cas; reject the forward carrier identity.

The @0 nonflat continuation tensors the flag 2ℤ⊂ℤ with ℤ/2 concentrated at degree zero. The ambient tensor is ℤ/2 but its degree-zero filtration term is zero. The actual graded comparison kills the nonzero degree-zero tensor class and sends the degree-one generator to a nonzero class. Co-develop the existing integral tensor/map, image, sum and quotient ports; do not impose flatness or a free basis on this domain.
