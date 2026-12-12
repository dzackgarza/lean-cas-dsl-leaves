# Extension-of-scalars total category

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.modules_over_rings_ext`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Ordinary base change is a first-class category operation, not a geometric feature. For the first finite-free interface use Modules@0 and ModulesTotal@0; co-develop the admitted presented inputs with Modules@1 and ModulesTotal@1. The elementary map-extension regression is [scalar-change-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/scalar-change-v0.cas), independent of the later presented and coextension workloads.

**Concrete native-source demand.** [test_scalar_change_between_z_and_q.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_scalar_change_between_z_and_q.sage) and the independent [scalar-change-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/scalar-change-v1.cas): Actual extension/restriction unit and counit and the retained coefficient arrow.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A point is (R,M) in the cocartesian Grothendieck construction of R↦Mod_R. An arrow over q:R→S is the actual S-linear map q_!M→N, q_!M=S⊗_R M. Compose by the selected scalar-extension composition comparison. | fib.modules_ext, fun.modules_ext.ring; FibrationRegistration.modulesOverRingsExtCategory. |
| @0 | The cocartesian lift of q at M retains q_!M and its identity map over q. Compute the adjunction comparison Hom_S(q_!M,N)≃Hom_R(M,q^*N), with actual unit/counit, giving both presentations of the semilinear arrow. | Existing extension/restriction adjunction, ModulesTotal@0 and FibrationRegistration. |
| @0 | The regular section R↦(R,R), with actual extension comparison S⊗_R R≅S, acts on coefficient maps. Retain the fibrewise module and map action and the projection to R. | fun.modules_ext.regular_section, regularSectionDeclaration. No unconditional underlying-set functor that forgets the base-change data. |

## Version 0

Commutative base rings of the initial scalar and ordinary module domains; finite free and selected finitely presented integral modules, scalar extension along named coefficient maps and actual morphisms.
