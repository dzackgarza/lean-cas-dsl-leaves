# Hausdorff Topological Commutative Monoids category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.hausdorff_topological_commutative_monoids`. **Original source demand:** `cat.hausdorff_topological_commutative_monoids`: [reconstructed_extensions_20261024.complete.rx09.degree_five](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx09-successor-series.cas#L29).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#cathausdorff_topological_commutative_monoids-hausdorfftopologicalmonoids) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/series.cas), [rx09-successor-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx09-successor-series.cas), [rx09-constant-one-rejection.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx09-constant-one-rejection.cas). Required closure: Actual family and summability admission before native evaluation; [020-rings](../020-rings/spec.md)@3 and [001-sets](../001-sets/spec.md)@6.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For commutative R, PowerSeries R with its declared t-adic additive topology is the actual HausdorffTopologicalCommutativeMonoids object. The functor to AdditiveCommutativeMonoids acts on it and the actual declared maps. | obj.hausdorff_topological_monoids.power_series, fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid. **Original source demand:** `fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid`: [reconstructed_extensions_20261024.complete.rx09.degree_five](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx09-successor-series.cas#L29); `obj.hausdorff_topological_monoids.power_series`: [reconstructed_extensions_20261024.complete.rx09.degree_five](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx09-successor-series.cas#L29). |
| @0 | For Y in this topological category and I∈Ob(Sets), summableFamilies(Y,I)={f:I→U(Y):Summable f} is the declared Sets object. The corresponding sum maps to U(Y) are the Sets-owned binders at their actual scalar/series specializations. The summability proposition is an admission condition, not an engine convergence flag. | obj.sets.summable_families, bind.sets.real_series, bind.sets.complex_series, bind.sets.power_series_sum. Summability is a mathematical domain hypothesis; no backend success implies it. |
| @0 | For Hausdorff additive commutative topological monoid Y and family a:I→U(Y), the net indexed by finite subsets of I has value Σ_{i∈F} a_i. Summable-family object is the subtype where the net has a limit; its sum is the unique limit (Hausdorff). A continuous additive monoid hom f:Y→Z maps a summable family to f∘a and commutes with the sum; selected bijection of index sets induces equal sum. Finite-support families compare with the ordinary finite fold.  | Actual topological summability classifier, finite-subset net and HasSum comparison. |
| @0 | For t-adic R[[t]], admit families for which each finite truncation has finitely many nonzero terms (sufficient condition for the stated discrete coefficient topology). Their sum is the unique series whose coefficients are the finite sums of the corresponding coefficients. Retain the actual family and coefficient/truncation maps; coefficientwise finite support is an admitted mathematical hypothesis, not a finite precision limit substituted for the whole sum.  | Algebra/Series and SuccessorSeries, actual complete separated t-adic ring comparison. |

## Version 0

The actual additive Hausdorff topological monoids of the admitted real/complex scalar and formal power-series domains. Use fun.hausdorff_topological_commutative_monoids.additive_commutative_monoid and obj.hausdorff_topological_monoids.power_series (Algebra/Series). Summable families carry their actual index object and independent summability evidence. The finite-demand coefficient computations of the power-series sum use the actual declared summability and coefficient interfaces; preserve the full successor family and reject the constant-one nonsummable family before dispatch. Co-develop Rings@3 and Sets@6, not a separate numeric convergence oracle.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
