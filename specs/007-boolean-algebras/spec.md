# Boolean Algebras category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.boolean_algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catboolean_algebras-booleanalgebras) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [finite-boolean-algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-boolean-algebra-v0.cas) and the finite-supported operations of [sets-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/sets-v1.cas). Required closure: selected power object, finite map action and actual point/subset predicates in [001-sets](../001-sets/spec.md)@1 and [006-subobjects-sets](../006-subobjects-sets/spec.md)@0.

**@1.** [finite_sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/finite_sets.cas), [finite-sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/finite-sets.cas), [ellipses.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/ellipses.cas), and spike/functions.cas. Co-develop explicit named finite subsets with [001-sets](../001-sets/spec.md)@2 and [006-subobjects-sets](../006-subobjects-sets/spec.md)@1; symbolic cases use Sets@4 and Subobjects(Sets)@2. Original source demand links below identify the intrinsic operations, not the first supported ambient.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), BoolAlg.of(Set X)∈Ob(BooleanAlgebras) is the power Boolean algebra. Forget:BooleanAlgebras⥤Sets with actual Boolean homomorphism action. | obj.boolean_algebras.power_set, fun.boolean_algebras.forget. **Original source demand:** `fun.boolean_algebras.forget`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14); `obj.boolean_algebras.power_set`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14). |
| @0 | For B∈Ob(BooleanAlgebras), union_B,inter_B,diff_B,symmDiff_B:U(B)×U(B)⟶U(B); subset_B:U(B)×U(B)⟶Ω, the selected order predicate. On 𝒫(X) these are union/intersection/difference/symmetric difference/containment. | op.boolean_algebras.union, op.boolean_algebras.inter, op.boolean_algebras.diff, op.boolean_algebras.symm_diff, op.boolean_algebras.subset. For power objects these are actual set operations. **Original source demand:** `op.boolean_algebras.diff`: [finite_sets.difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L14); `op.boolean_algebras.inter`: [finite_sets.intersection](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L11); `op.boolean_algebras.subset`: [finite_sets.intersection_subset](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L38); `op.boolean_algebras.symm_diff`: [finite_sets.symmetric_difference](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L17); `op.boolean_algebras.union`: [finite_sets.subset_union](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L35). |
| @0 | Require complement_B:U(B)⟶U(B) and bottom_B,top_B:1⟶U(B), or use the actual declared difference with top. For a power Boolean algebra top is X and bottom is ∅. | Use the existing whole-subobject identity and its classified power-object point for top, and the existing empty power-object point for bottom. Derive complement by the registered difference; no new port. Do not define relative to a different ambient. |
| @0 | For the selected Boolean algebra of subsets, finite joins/meets, complement and difference are the actual operations of the power object, with empty join/bottom and empty meet/top. Derive finite joins/meets by the coherent associative, commutative operations and bounds, without separate leaf ports. Inclusion is its order. | finite-boolean-algebra-v0.cas; finite-set operations and actual subset inclusion. |
| @0 | For every map of sets f:X→Y, inverse image 𝒫(Y)→𝒫(X) is a homomorphism of complete Boolean algebras: it preserves ⊥, ⊤, complements, and arbitrary unions and intersections; its underlying set map is the actual preimage action. Direct image has no such general lift. No finiteness of X or Y is a hypothesis; at version 0 the computation is required for finite X and Y. | Establish the typed preimage Boolean homomorphism at lean-categories using Mathlib BoolAlg and the pointwise preservation laws; reuse the Sets@1 inverse-image map and the existing power-object identifications. Its forgetful image is the actual inverse-image map. No separate leaf port. |
| @1 | Extend the same operations to the explicit finite subsets of named ambient objects and admitted symbolic subsets, preserving the actual chosen power object. Finite subsets of an infinite ambient are not closed under complement. | Same declarations and chosen ambient; decision of subset/equality restricted to supported representations. |

## Version 0

The finite power object of a selected finite carrier is the admitted full Boolean algebra (Foundation/PowerSets, obj.boolean_algebras.power_set and fun.boolean_algebras.forget). Wire union, inter, diff, symm_diff and subset under op.boolean_algebras.* on actual elements of that power object. Retain the ambient, actual subset members and native extensional equality; complement is relative to that ambient. Also support the finite-operand binary operations and order on explicit finite subsets of Symbols: these are computations in the actual power Boolean algebra of Symbols, not a Boolean algebra of finite subsets. No top or general complement on that infinite ambient is promised at @0. Reuse the actual inverse-image action of finite maps as a Boolean homomorphism; preserve its endpoints and underlying arrow. The finite fixture checks the complement, both bounds and a noninjective direct-image counterexample.

## Version 1

Extend the subset operations to explicit finite subsets of named countable or algebraic ambient sets, and the admitted symbolic progression/image/predicate subsets of Sets@4. Use the actual selected decidable domains of the predicate interfaces for membership/equality/subset; do not replace these with a propositional truth-table comparison divorced from the ambient.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
