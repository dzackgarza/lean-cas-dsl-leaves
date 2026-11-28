# Cardinals category implementation

Category: `cat.cardinals`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | finite(n:ℕ) → Discrete(Cardinal); equal(κ,λ) → Prop on finite cardinal objects; pow(κ,λ) → Cardinal on finite values (including zero exponent) | lit.cardinals; declared equality; required finite restriction of Cardinal.power with its actual formal signature. |
| @0 | toCardinalities(κ) → κ as an object of Cardinalities; map the actual equality arrow to its order arrow. | fun.cardinals.to_cardinalities. |
| @1 | aleph0() → Discrete(Cardinal); extend equal and toCardinalities to finite cardinals and ℵ₀. | lit.cardinals; do not identify different infinite cardinals by an infinity sentinel. |

## Version 0

Discrete Cardinal category with finite values, as in Foundation/Cardinality and lit.cardinals. Exact arbitrary natural-size literals and equality of their denotations. Include the finite restriction of Cardinal.power (including 0^0 as 1) as required for cardinality of power objects; establish its actual typed map and admission upstream. Inputs/results are cardinal values, not machine integers or raw collection sizes. Core(Sets) supplies the cardinality functor's source.

## Version 1

Extend the literal/data domain to aleph0 and actual equality/comparison on finite or countably infinite cardinals. No arbitrary uncountable arithmetic is implied. A named infinite carrier must supply the actual cardinal rather than a generic infinity tag; the target ordered category is Cardinalities. Finite and countable domains suffice for the named scalar/polynomial/vector workloads.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
