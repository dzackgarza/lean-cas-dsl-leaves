# Ordinals

Category: `cat.ordinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Ordinals occur as actual indexing objects for diagrams and selected orders. Depends on Cardinalities and the well-order comparisons.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The category is the thin category of ordinals, with arrow α→β iff α≤β. Compute finite and named ordinal comparisons and actual inequalities. | Foundation/Ordinals.lean, ordinalsCategory and ordinals_hom_iff. |
| @0 | Ordinal sum/product/power and Hessenberg natural sum/product are the actual distinct operations. On the stated notation domain compute admitted arithmetic expressions staying in the domain, or retain the exact formal expression when not in it; e.g. 1+ω=ω but ω+1>ω. | ordinalSum, ordinalProduct, ordinalPower, naturalSum, naturalProduct and registered actions. |
| @0 | Card:Ordinals→Cardinalities acts on actual ordinal inequalities; finite ordinal n maps to finite cardinal n, all nonzero infinite ordinals of the stated domain have cardinal ℵ₀. | fun.ordinals.card; actual cardinality of ordinal representatives. |

## Version 0

Finite ordinals and the named ω, including the admitted elementary exact ordinal arithmetic expressions with their formal comparison. Keep ordinary and natural sum/product distinct; no general ordinal decision algorithm is promised.
