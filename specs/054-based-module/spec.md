# Finite-rank based modules

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.based_module`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md).

## Workload and dependency closure

**@0.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage); [category_construction_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_spec.sage), [category_construction_structure_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_construction_structure_spec.sage) and [category_examples_spec.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/category_examples_spec.sage); coordinate comparisons in [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Free-module property, finite generation and a selected basis are distinct. Use actual free cover/abstract linear map and chosen frame, comparing coordinate presentations when selected; [025-modules-r](../025-modules-r/spec.md) and [051-free-cover-indexed](../051-free-cover-indexed/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

**Additional source demand (#10).** [Object discovery and selected carrier transport](https://github.com/dzackgarza/cas-dsl/blob/d89b416/tests/category-versions/object-discovery.cas) consumes the actual basis comparison over ZMod(5), ℤ and ℝ, including rank zero; this is the post-baseline inspection consumer, not a prerequisite to the first ordinary category computation.

## Mathematical API

Use the [higher-categorical API notation](../README.md#mathematical-api-notation). These are selected domain requirements of the existing formal categories, not new kernel types.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | At n∈ℕ specialize IndexedBasedModule to I=Fin(n). The frame is e:F_R(Fin(n))≅M with selected finite-support comparison to R^n. Evaluate e and e⁻¹ and transport along selected basis permutations; use the actual basis-preserving hom e′∘e⁻¹ at fixed n. | Actual BasedModule R (Fin n), finite specialization of IndexedBasedModule. |
| @0 | The finite rank n observed via the selected basis is a point of ℕ; the intrinsic rank of M is the corresponding cardinal under the admitted rank hypothesis. Forget to FreeCover and the free-module property using the actual frame. | Core(Mod_R), finite-cardinal comparison, basedModuleToFreeCover. |

| @0 | For the selected augmentation e:F_R(Fin n)≅M, select c:U(M)≅Vec(U(R),n) with forward κ∘U(e⁻¹) and inverse U(e)∘κ⁻¹, where κ is the actual finite-support/function comparison. For BasedVec(R,n), the augmentation is the standard linear equivalence to the registered vector module. Both endpoints and both maps are retained; transport a selected ranking of the target through c, not through another basis of equal rank. | BasedModule, Finsupp.linearEquivFunOnFinite; selected carrier route and required comparison declaration at the formal owner; [#10](https://github.com/dzackgarza/cas-dsl/issues/10). |

## Version 0

The finite-index specialization of IndexedBasedModule@0, including zero rank. The actual selected frame and coefficient ring remain attached.
