# Cardinals category implementation

Category: `cat.cardinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Cardinals=Disc(Cardinal). A finite cardinal literal n denotes the object ⟨(n:Cardinal)⟩, not the natural point n. Equality is equality in this discrete category. For κ,λ∈Ob(Cardinals), require the object operation (κ,λ)↦⟨κ.as ^ λ.as⟩ (the actual Pow Cardinal Cardinal operation) on finite cardinals, and its discrete equality-arrow action. The finite result remains a cardinal. The actual functor Disc(ℕ)→Cardinals sends n to ⟨Cardinal.mk(Fin n)⟩; its image is the full finite-cardinal subcategory. It is an equivalence onto that image, by Nat.cast_injective (using the CharZero instance for Cardinal) and the definition of finite cardinal. The inverse finite observation is a point of ℕ after decoding; it is not defined on infinite cardinals. | lit.cardinals; declared equality; required finite-cardinal comparison and finite restriction of cardinal exponentiation (the actual Pow Cardinal Cardinal instance) with its actual formal signature. |
| @0 | CardinalsToCardinalities : Disc(Cardinal)⥤Cardinalities, ⟨κ⟩↦κ, and the actual equality arrow maps to the corresponding inequality arrow. | fun.cardinals.to_cardinalities. |
| @0 | Finite cardinal sum and product are induced by disjoint union and cartesian product of representatives. Finite indexed sums/products include zero and one for the empty family. Exponentiation is induced by function objects. All values remain cardinal objects; use their actual comparisons to finite set constructions. | Mathlib Cardinal addition/multiplication/power and cardinality functor. |
| @0 | A finite cardinal κ has the Fin(n) representative for the unique natural observation n with card Fin(n)=κ; an isomorphism to a supplied representative X requires a selected point of its enumeration fibre. | Finite-cardinal comparison and Core(Sets). |
| @1 | The literal ℵ₀ denotes ⟨Cardinal.aleph0⟩∈Ob(Cardinals). Extend actual equality and the preceding functor to this object and finite cardinal objects. | lit.cardinals; do not identify different infinite cardinals by an infinity sentinel. |
| @1 | For finite and ℵ₀ inputs, sum with an infinite summand is ℵ₀; product with zero is zero, and product with an infinite factor and nonzero other factor is ℵ₀. Extend exponentiation to finite exponents, bases zero/one and countably infinite exponent. For 2≤κ≤ℵ₀, κ^ℵ₀=2^ℵ₀; retain the continuum cardinal expression, not an infinity sentinel. | Mathlib Cardinal arithmetic, exact finite/countable comparisons; no CH-dependent decision. |

## Version 0

Discrete Cardinal category with finite values, as in Foundation/Cardinality and lit.cardinals. Exact arbitrary natural-size literals and equality of their denotations. Include the finite restriction of cardinal exponentiation (the actual Pow Cardinal Cardinal instance) (including 0^0 as 1) as required for cardinality of power objects; establish its actual typed map and admission upstream. Inputs/results are cardinal values, not machine integers or raw collection sizes. Core(Sets) supplies the cardinality functor's source.

## Version 1

Extend the literal/data domain to aleph0, the specified finite/countable arithmetic, the continuum cardinal 2^aleph0 arising from mapping objects, and comparisons within this domain. No arbitrary uncountable arithmetic is implied. A named infinite carrier must supply the actual cardinal rather than a generic infinity tag; the target ordered category is Cardinalities. Finite and countable domains suffice for the named scalar/polynomial/vector workloads.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
