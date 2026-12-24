# Graded modules

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Graded(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Basic Sage Graded and ModulesWithBasis.Graded construction; tensor algebra and parity refinements depend on it. Co-develop Modules@0–1 (including presented integral pieces), its tensor and quotient interfaces, and the graded operations of AlgAss(R)@0. The category of degree families and its evaluation do not depend on algebra objects.

**Concrete native-source demand.** [test_graded_modules_archive.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_graded_modules_archive.sage) and the independent [graded-filtered-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/graded-filtered-v0.cas): Distinct homogeneous components and actual degree-preserving maps.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a selected discrete index I, GradedObject I (Mod_R) consists of families M_i and degree-preserving maps f_i:M_i→N_i; degree evaluation is the actual functor to Mod_R. Direct sum realizes the underlying graded module, with each degree inclusion and projection. A supplied underlying linear map admits a graded lift precisely when it preserves each selected degree; retain its actual component f_i with iota_N,i f_i = f iota_M,i. The component maps determine f on the sum. For the admitted finite generating families check degree preservation on the actual homogeneous generators, not the host class or carrier. | LeanCategories/Modules/Graded.lean: GradedModuleCat, gradedModuleEval. |
| @0 | For commutative R and an additive grading monoid I, the tensor product of I-graded R-modules has degree k equal to ⊕_{i+j=k}M_i⊗_R N_j. This is a direct sum over all pairs with i+j=k, possibly infinitely many, and it is defined for all graded modules without a condition on their supports; the symmetry M⊗N≅N⊗M needs I commutative. At version 0 the computation is required for modules with finitely many nonzero degrees. Its maps, pure tensors and unit/associativity comparisons come from the actual module tensors. For a group grading, shifts translate degrees with their actual maps. | Actual monoidal structure on graded objects; separate degree indexing and underlying scalar ring. |
| @0 | For a graded algebra, homogeneous multiplication has components A_i⊗A_j→A_{i+j}; evaluate the actual degree projections and unit. Tensor, symmetric and exterior algebra grading is their actual degree-family construction. | Actual algebra objects in the graded monoidal category; AlgAss(R) and degree evaluation. |

## Version 0

Finite-support families of finite-dimensional field modules and finitely
presented integral modules, including torsion pieces arising from
Filtered(Mod_R)@0. Co-develop the latter with Modules@1 and its actual
quotients; do not require a homogeneous free basis for a torsion piece.
An index outside the displayed support has the zero module. The finite
support of a family and the finite support of a point in a direct sum
are distinct. In particular the tensor algebra on a nonzero finite free
module over ℚ has nonzero pieces in unbounded degrees. Its selected
word grading is also admitted at @0: retain the native on-demand degree
pieces, homogeneous generator maps, products and finite-support points,
without materializing all pieces. Degree convolution on the nonnegative
word grading uses only the finitely many pairs i+j=k; this does not
license an infinite convolution on arbitrary group-indexed families.
Later coefficient domains use the same checked public graded-map
constructions once their required module operations are available on the
whole admitted domain.

The independent graded-filtered-v0.cas continuation must use the
actual degree-one torsion pieces and the component action of the induced
graded map. Reject an underlying map that changes selected degrees,
even if it is a valid linear map.
