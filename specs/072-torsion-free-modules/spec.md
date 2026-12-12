# Torsion-free modules

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.torsion_free_modules`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic property/reflection and quotient distinctions in ordinary module calculus. Depends on Modules@1, FreeCover and Quotients(Mod_R).

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Full subcategory of modules with the selected torsion-free property. Inclusion sends actual objects and all module morphisms; it is not a chosen free basis. | Catalogue/Semantics/Modules/TorsionFree.lean, cat.torsion_free_modules. |
| @0 | On the admitted integral PID presentation compute the torsion-free quotient with actual projection and its universal factorization through torsion-free targets. A chosen splitting or basis is a point of its distinct presentation fibre. | Actual torsion submodule, quotient and full-subcategory lift. On a domain any map to a torsion-free module kills all torsion, proving the factorization. |

## Version 0

Finite free ℤ and field modules, selected integral finite presentations with actual torsion submodule and quotient. Only domains with the actual torsion-free classifier of the formal owner.
