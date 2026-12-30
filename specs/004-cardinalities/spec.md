# Cardinalities category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.cardinalities`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

**@0.** [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas), [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas) and named cardinal comparisons. Required closure: Actual inclusion of discrete cardinal objects into their order category; [003-cardinals](../003-cardinals/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

**Concrete native-source demand.** [test_cardinal_and_ordinal_order_morphisms.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_cardinal_and_ordinal_order_morphisms.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Composition and arithmetic of actual order arrows, including absent reverse arrow.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Cardinalities is the category of the preorder (Cardinal,≤). For κ,λ∈Ob(Cardinalities), decide κ≤λ on admitted finite/ℵ₀/continuum comparisons (finite domain co-developed with Cardinals@0, named infinite domain with Cardinals@1). The mathematical hom is the unique κ⟶_Cardinalities λ admitted by κ≤λ. Id and composition use reflexivity/transitivity. A computational decision is distinct from the proof needed to construct that arrow. | Foundation/Cardinality: actual preorder category on Cardinal; cardinalities_hom_iff. Require typed decided comparison where computation is demanded; a true computed Boolean is not itself a proof of an inequality. |
| @0 | For κ=λ the equality arrow in Disc(Cardinal) maps to the actual inequality arrow by CardinalsToCardinalities. Compare the actual cardinal denotations. | fun.cardinals.to_cardinalities is Cardinals-owned; no duplicate ordering based on wire tags. |
| @0 | Compare the admitted finite, ℵ₀ and specified continuum cardinals using the actual cardinal order; preserve the finite-cardinal/natural comparison. | Cardinals@0/@1; actual rank and cardinality comparisons, with the named inequalities at Cardinals@1. |
| @0 | Cardinal sum and product act on actual pairs of inequality arrows by monotonicity. On the positive-base domain, exponentiation also acts on pairs of inequalities: for 0<a≤b and c≤d, a^c≤b^d. Use the actual arithmetic and order proofs, retaining the output inequality, not a comparison of tags. Reject CardinalPowerMap on 0→0 and 0→1 at mathematical admission: the claimed output 1→0 does not exist. This does not prohibit the ordinary object computation 0^0=1. | Injections of representatives induce disjoint-union/product injections; for powers, extend along the exponent injection using a chosen element of the nonempty larger base. Independence of the choice follows because the target is thin. |

## Version 0

Use Foundation/Cardinality: the thin category on Cardinal with an arrow k -> l precisely when k <= l. The functor fun.cardinals.to_cardinalities maps discrete cardinal objects/equality arrows to that order. On finite values, aleph0 and the specified continuum expression, compute the declared comparison where demanded and retain the actual selected inequality arrow. The formal category and its equality/order evidence do not come from an engine infinity sentinel.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
