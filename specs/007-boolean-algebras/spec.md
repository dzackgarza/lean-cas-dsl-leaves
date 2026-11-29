# Boolean Algebras category implementation

Category: `cat.boolean_algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catboolean_algebras-booleanalgebras) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [finite_sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/finite_sets.cas). Required closure: Selected power object and actual point/subset predicates in [001-sets](../001-sets/spec.md) and [006-subobjects-sets](../006-subobjects-sets/spec.md).

**@1.** [finite-sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/finite-sets.cas), [ellipses.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/ellipses.cas). Required closure: Selected power object and actual point/subset predicates in [001-sets](../001-sets/spec.md) and [006-subobjects-sets](../006-subobjects-sets/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), BoolAlg.of(Set X)∈Ob(BooleanAlgebras) is the power Boolean algebra. Forget:BooleanAlgebras⥤Sets with actual Boolean homomorphism action. | obj.boolean_algebras.power_set, fun.boolean_algebras.forget. **Original source demand:** `fun.boolean_algebras.forget`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14); `obj.boolean_algebras.power_set`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14). |
| @0 | For B∈Ob(BooleanAlgebras), union_B,inter_B,diff_B,symmDiff_B:U(B)×U(B)⟶U(B); subset_B:U(B)×U(B)⟶Ω, the selected order predicate. On 𝒫(X) these are union/intersection/difference/symmetric difference/containment. | op.boolean_algebras.union, op.boolean_algebras.inter, op.boolean_algebras.diff, op.boolean_algebras.symm_diff, op.boolean_algebras.subset. For power objects these are actual set operations. **Original source demand:** `op.boolean_algebras.diff`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14); `op.boolean_algebras.inter`: [finite_sets.intersection](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L11); `op.boolean_algebras.subset`: [finite_sets.intersection_subset](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L38); `op.boolean_algebras.symm_diff`: [finite_sets.symmetric_difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L17); `op.boolean_algebras.union`: [finite_sets.subset_union](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L35). |
| @0 | Require complement_B:U(B)⟶U(B) and bottom_B,top_B:1⟶U(B), or use the actual declared difference with top. For a power Boolean algebra top is X and bottom is ∅. | Required expose selected Boolean complement and bounds, or derive by the registered difference and actual top/bottom; do not define relative to a different ambient. |
| @0 | For the selected Boolean algebra of subsets, finite joins/meets, complement and difference are the actual operations of the power object, with empty join/bottom and empty meet/top. Inclusion is its order. | finite_sets.cas; finite-set operations and actual subset inclusion. |
| @1 | Extend the same morphisms to the explicit finite subsets of named ambient objects and the specified symbolic subsets, preserving the actual chosen power object. | Same declarations and chosen ambient. Decision of subset/equality restricted to supported representations. |
| @1 | Apply the same operations to the admitted named and symbolic ambient sets, retaining the actual power object (finite subsets of an infinite ambient are not closed under complement). | spike/finite-sets.cas; ellipses.cas; actual finite-supported and selected symbolic predicates. |

## Version 0

The finite power object of a selected finite carrier is the admitted Boolean algebra (Foundation/PowerSets, obj.boolean_algebras.power_set and fun.boolean_algebras.forget). Wire union, inter, diff, symm_diff and subset under op.boolean_algebras.* on actual elements of that power object. Retain the ambient, actual subset members and native extensional equality; complement, when demanded, is relative to that ambient.

## Version 1

Extend the subset operations to explicit finite subsets of named countable or algebraic ambient sets, and the admitted symbolic progression/image/predicate subsets of Sets@4. Use the actual selected decidable domains of the predicate interfaces for membership/equality/subset; do not replace these with a propositional truth-table comparison divorced from the ambient.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
