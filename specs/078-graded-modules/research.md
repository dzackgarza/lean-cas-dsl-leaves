# Graded modules — implementation research

## Version 0

Reuse Sage Extensions [graded_modules](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/graded_modules.py) and [graded_direct_sums](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/graded_direct_sums.py), which retain the actual degree-preserving map, and [graded_algebras](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/algebras/graded_algebras.py) for the homogeneous operations. Sage [Modules.Graded](https://doc.sagemath.org/html/en/reference/categories/sage/categories/modules.html) and its CombinatorialFreeModule/graded algebras supply actual homogeneous bases and tensor computations. Oscar [graded_free_module](https://docs.oscar-system.org/stable/CommutativeAlgebra/ModulesOverMultivariateRings/free_modules/) and Macaulay2 graded modules offer native alternatives, including graded relation data; keep the existing selected graded module and map interface for these initial finite-support domains. SymPy/Symox/Symplex polynomial grading and FLINT/PARI arithmetic may compute particular coefficients, not the actual degree-family maps. No new graded object machinery is needed in the kernel.

**Actual native call path and source demand.** [graded modules source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/graded_modules.py) constructs the family with GradedModules(R)(pieces), exposes graded_piece(degree), homogeneous_components() and degree-preserving morphism component(degree). [graded direct sum source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/graded_direct_sums.py) supplies from_component, injection(degree), projection(degree) and from_maps(codomain,maps); use them for the actual tensor convolution degree sums and map components. [native workload](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_graded_modules_archive.sage) requires the homogeneous components of x+y² in the tensor algebra on ℚ², of degrees 1 and 2, and noncommuting xy and yx. This is direct evidence for degree and multiplication, not merely a proposed graded class. Oscar/Macaulay2 polynomial graded modules are relevant when the selected object has that polynomial presentation; replacing a finite degree-family already supported here loses its original placements without additional conversions.


The [pinned direct-sum implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/modules/graded_direct_sums.py)
has an unframed `_DirectSumOfModules` for arbitrary module pieces as well
as a framed realization. Its `injection`, `projection`, and
`from_maps` operate on the actual piece modules, not free coordinates.
For an infinite index, the source does not infer a frame by enumerating
the family. Reuse the unframed construction for nonsplit filtration
quotients; a selected presentation is not evidence of freeness.
For a supplied underlying arrow the [graded Mor source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/modules/graded_modules.py)
checks homogeneous generator images with `check=True`; its validator
rejects a decided false law, but an undecided law is not a proof.
Use the actual component maps (or a discharged preservation law);
do not let an unchecked native constructor admit arbitrary maps.
The historical [validator correction](https://github.com/dzackgarza/research/commit/54428d72fbb4aec03d254f77bbf1758f7f0aed45)
removed a host-class test that could skip this law. The formal
[GradedModuleCat and gradedModuleEval](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/Graded.lean)
already apply to arbitrary ModuleCat objects, not just free ones.
