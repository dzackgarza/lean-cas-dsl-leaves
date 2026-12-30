# Cardinals category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.cardinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the contract generated from the accepted mathematical declarations under [MTH001](../../CONTRIBUTING.md) (co-developed for the initial joint release, released thereafter). Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcardinals-card) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [sets-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/sets-v0.cas), [finite-sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/finite-sets.cas), [ideal-generators-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/ideal-generators-v0.cas). Required closure: Finite set cardinality, finite powers and exact comparison with natural points, including rank; [002-core-sets](../002-core-sets/spec.md) and [030-core-modules-r](../030-core-modules-r/spec.md).

**@1.** [sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/sets.cas), [enumeration.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/enumeration.cas). Required closure: Named countability and empty-product cases; [045-countable-sets](../045-countable-sets/spec.md)@0. The polynomial/module observations consume its @1 domain only when those carriers are admitted; no new cardinal arithmetic or later dependency for named scalar observations.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

**Concrete native-source demand.** [test_cardinal_and_ordinal_order_morphisms.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_cardinal_and_ordinal_order_morphisms.sage) and the independent [ordered-cardinals-ordinals-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordered-cardinals-ordinals-v0.cas): Finite cardinal arithmetic, explicit natural observation and action on actual inequality arrows.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Cardinals=Disc(Cardinal). A finite cardinal literal n denotes the object ⟨(n:Cardinal)⟩, not the natural point n. Equality is equality in this discrete category. For κ,λ∈Ob(Cardinals), require the object operation (κ,λ)↦⟨κ.as ^ λ.as⟩ (the actual Pow Cardinal Cardinal operation) on finite cardinals, and its discrete equality-arrow action. The finite result remains a cardinal. The actual functor Disc(ℕ)→Cardinals sends n to ⟨Cardinal.mk(Fin n)⟩; its image is the full finite-cardinal subcategory. It is an equivalence onto that image, by Nat.cast_injective (using the CharZero instance for Cardinal) and the definition of finite cardinal. The inverse finite observation is a point of ℕ after decoding; it is not defined on infinite cardinals. | lit.cardinals; declared equality; required finite-cardinal comparison and finite restriction of cardinal exponentiation (the actual Pow Cardinal Cardinal instance) with its actual formal signature. **Original source demand:** `lit.cardinals`: [composed.root_count](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/composed.cas#L9). |
| @0 | CardinalsToCardinalities : Disc(Cardinal)⥤Cardinalities, ⟨κ⟩↦κ, and the actual equality arrow maps to the corresponding inequality arrow. | fun.cardinals.to_cardinalities. |
| @0 | Finite cardinal sum and product are induced by disjoint union and cartesian product of representatives. Finite indexed sums/products include zero and one for the empty family. Exponentiation is induced by function objects. All values remain cardinal objects; use their actual comparisons to finite set constructions. | Mathlib Cardinal addition/multiplication/power and cardinality functor. |
| @0 | A finite cardinal κ has the Fin(n) representative for the unique natural observation n with card Fin(n)=κ; an isomorphism to a supplied representative X requires a selected point of its enumeration fibre. | Finite-cardinal comparison and Core(Sets). |
| @1 | The literal ℵ₀ denotes ⟨Cardinal.aleph0⟩∈Ob(Cardinals). Extend actual equality and the preceding functor to this object and finite cardinal objects. | lit.cardinals; do not identify different infinite cardinals by an infinity sentinel. |
| @1 | For admitted finite cardinals and ℵ₀, finite sums/products use the cardinal of the corresponding coproduct/product. Handle zero factors and the empty family exactly. For the named continuum expression define κ=2^ℵ₀ by the actual cardinal exponentiation. The named cardinalities of ℝ, ℂ, ℂ−ℚ and 𝒫(ℕ) compare to κ through their formal cardinality theorems; the primes have cardinal ℵ₀. These are formal invariant computations, not enumeration or a decision procedure for arbitrary cardinal equality. | sets.cas; spike/enumeration.cas N26; historical X06–X07; use Mathlib cardinality of reals/complexes, Cardinal.mk_set and infinitude of primes. Register actual named comparisons at the mathematical owner, with the precise cardinal universe. |

## Version 0

Discrete Cardinal category with finite values, as in Foundation/Cardinality and lit.cardinals. Exact arbitrary natural-size literals and equality of their denotations. Include the finite restriction of cardinal exponentiation (the actual Pow Cardinal Cardinal instance) (including 0^0 as 1) as required for cardinality of power objects; establish its actual typed map and admission upstream. Inputs/results are cardinal values, not machine integers or raw collection sizes. Core(Sets) supplies the cardinality functor's source.

## Version 1

Extend the literal/data domain to aleph0, the specified finite/countable arithmetic, the continuum cardinal 2^aleph0 arising from mapping objects, and comparisons within this domain. No arbitrary uncountable arithmetic is implied. A named infinite carrier must supply the actual cardinal rather than a generic infinity tag; the target ordered category is Cardinalities. Finite and countable domains suffice for the named scalar/polynomial/vector workloads.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
