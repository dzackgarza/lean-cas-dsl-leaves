# Graded modules

Category family: `Graded(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Basic Sage Graded and ModulesWithBasis.Graded construction; tensor algebra and parity refinements depend on it. Depends on Modules and AlgAss(R) co-developed.

**Concrete native-source demand.** [test_graded_modules_archive.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_graded_modules_archive.sage) and the independent [graded-filtered-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/graded-filtered-v0.cas): Distinct homogeneous components and actual degree-preserving maps.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a selected discrete index I, GradedObject I (Mod_R) consists of families M_i and degree-preserving maps f_i:M_i→N_i; degree evaluation is the actual functor to Mod_R. Direct sum realizes the underlying graded module, with each degree inclusion and projection on the finite-support domain. | LeanCategories/Modules/Graded.lean: GradedModuleCat, gradedModuleEval. |
| @0 | For an additive grading monoid I, tensor convolution has degree k equal to ⊕_{i+j=k}M_i⊗N_j, on the admitted finite-support domain. Its maps, pure tensors and unit/associativity comparisons come from the actual module tensors. For a group grading, shifts translate degrees with their actual maps. | Actual monoidal structure on graded objects; separate degree indexing and underlying scalar ring. |
| @0 | For a graded algebra, homogeneous multiplication has components A_i⊗A_j→A_{i+j}; evaluate the actual degree projections and unit. Tensor, symmetric and exterior algebra grading is their actual degree-family construction. | Actual algebra objects in the graded monoidal category; AlgAss(R) and degree evaluation. |

## Version 0

Finite-support families of finite free modules over the named rings, including ℤ- and ℕ-graded free modules with selected homogeneous frames. Later coefficient domains inherit the same actual graded maps when their module operations are available.
