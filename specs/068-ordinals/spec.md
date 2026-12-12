# Ordinals

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.ordinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Ordinals occur as actual indexing objects for diagrams and selected orders. Depends on Cardinalities@0 and Cardinals@0/@1 for the admitted finite and ℵ₀ results, and co-develops the finite/named well-order comparisons of WellOrderedSets@0 and Core(WellOrderedSets)@0. The finite part does not depend on the named infinite domains.

**Concrete native-source demand.** [test_ordinals_archive_reconciliation.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_ordinals_archive_reconciliation.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Ordinary versus natural ordinal products, powers and their actual cardinality comparisons.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | The category is the thin category of ordinals, with arrow α→β iff α≤β. Compute finite and named ordinal comparisons and actual inequalities. | Foundation/Ordinals.lean, ordinalsCategory and ordinals_hom_iff. |
| @0 | Ordinal sum/product/power and Hessenberg natural sum/product are the actual distinct operations. On the stated notation domain compute admitted arithmetic expressions staying in the domain; a demanded computation outside the supported domain is not supplied merely by retaining its formal expression; e.g. 1+ω=ω but ω+1>ω. | ordinalSum, ordinalProduct, ordinalPower, naturalSum, naturalProduct and the registered object operations; naturalSumMap and naturalProductMap for the joint arrow actions below. |
| @0 | Hessenberg natural sum and product act on actual pairs of inequality arrows. Their endpoints are the natural sum/product of the respective endpoints, with identity and composition laws (including finite indexed operations and their nullary cases). Use the existing naturalSumMap/naturalProductMap, naturalSumListMap/naturalProductListMap and naturalSumFunctor/naturalProductFunctor. Do not substitute ordinary arithmetic or cardinal operations. | Foundation/Ordinals.lean; registered natural_sum_map, natural_product_map and list variants. |
| @0 | Card:Ordinals→Cardinalities acts on actual ordinal inequalities; finite ordinal n maps to finite cardinal n, all infinite ordinals of the stated domain have cardinal ℵ₀. On actual arrows use Ordinal.card_le_card: the nonidentity ω→ω+1 goes to the identity of ℵ₀, while 2→ω goes to the nonidentity 2→ℵ₀. Preserve composition; the cardinal comparison does not reflect ordinal equality. | fun.ordinals.card; actual cardinality of ordinal representatives. |

## Version 0

Finite ordinals and the named ω with the finite recursive Cantor-normal-form expressions demanded by the source questions: ω+1, ordinary 2·ω and ω·2, 2^ω and ω², and their cardinality and natural arithmetic comparisons. Preserve actual ordinal coefficients and exponents; do not use an infinity sentinel. Keep ordinary and natural sum/product distinct; no general ordinal decision algorithm is promised. Execute the natural sum/product map continuation in ordered-cardinals-ordinals-v0.cas including mixed finite/infinite endpoints, sequential versus composite arrows, and the empty family (0 and 1). The finite controls need only Cardinals@0; the named infinite controls co-develop Cardinals@1.
