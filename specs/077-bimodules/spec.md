# Bimodules and handed scalar actions

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Bimod(R,S)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

**Independent mathematical continuation.** [`ordinary-structured-algebra-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordinary-structured-algebra-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Basic module scalar parameters, left/right action and tensor coherence; not a research-specific operation. Depends on the actual ring, ordinary module and scalar-map interfaces for the selected domains. Matrix-ring balancing needs rational finite free modules, not all integral or polynomial presentations. The separate twisted rational quadratic field control uses Fields@1; it does not depend on the real/complex embedding domain of Fields@2.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects M with left R-module and right S-module structures commuting; equivalently module object over the appropriate enveloping algebra when its base and hypotheses are specified. Maps preserve both actions. The projections to LeftMod_R and RightMod_S and Ab retain the respective actual maps. | FOUNDATIONS §§83–96; existing left ModuleCat and right modules via opposite ring. Establish actual bimodule family; no identification of Modules(R) and Bimod(R,R). |
| @0 | For selected M∈Bimod(R,S), N∈Bimod(S,T), relative tensor M⊗_S N∈Bimod(R,T) represents S-balanced biadditive maps with outer actions. Retain the pure tensor, balanced relation, unit and induced maps, and coherent composition comparisons. Regular bimodules are units. | FOUNDATIONS relative tensor and higher category of rings/bimodules, actual ordinary tensor model. |
| @0 | For q:R→S the companion/conjoint bimodules implement the appropriate extension and restriction with actual unit/counit. For commutative R, central bimodules compare with ordinary R-modules by identical left/right scalar action; general bimodules need not be central. | Actual adjunction and central-bimodule comparison, original parity FR-074 and slice 7–8. |

## Version 0

Finite free central bimodules over the admitted commutative rings, and finite-dimensional bimodules over the specified finite-dimensional ℚ-algebras with actual commuting ℚ-linear actions. Relative tensor on the latter uses the actual balanced quotient of the tensor over ℚ. Include the regular bimodule over Mat₂(ℚ) and the nonsymmetric ℚ(i) bimodule whose right action is conjugate-twisted. Keep both scalar actions explicit. For the regular matrix example retain the chosen balanced projection and both unit comparison maps; the induced action on compatible factor maps must factor through the very same selected source and target tensors and preserve composition. In the twisted field example retain the actual conjugation σ as the right-action parameter, not an inferred action on an equal carrier. For B={}_K K_σ, exercise B⊗_K B with the signed balancing relation j⊗1=−1⊗j and both actual descended outer actions on 1⊗1. Return the factor of xσ(y) into the regular bimodule, with actual inverse z↦z⊗1 and both inverse equations. Admit a proposed factor only when the supplied rule is balanced and outer-linear, and admit a bimodule arrow only when it preserves both selected actions and has admitted endpoints. Reject ordinary multiplication into the twisted module as a factor and the carrier identity B→{}_K K_K as a bimodule arrow. Reuse the same finite rational relation quotient and its mediator; no central tensor over K, additional formed category, specialized evaluator or carrier-based identification of actions. Use the independent kernel fixture’s balancing, map composition, inverse and handedness controls.
