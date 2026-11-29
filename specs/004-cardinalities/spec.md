# Cardinalities category implementation

Category: `cat.cardinalities`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Cardinalities is the category of the preorder (Cardinal,≤). For κ,λ∈Ob(Cardinalities), decide κ≤λ on admitted finite/ℵ₀ inputs. The mathematical hom is the unique κ⟶_Cardinalities λ admitted by κ≤λ. Id and composition use reflexivity/transitivity. A computational decision is distinct from the proof needed to construct that arrow. | Foundation/Cardinality: actual preorder category on Cardinal; cardinalities_hom_iff. Require typed decided comparison where computation is demanded; a true computed Boolean is not itself a proof of an inequality. |
| @0 | For κ=λ the equality arrow in Disc(Cardinal) maps to the actual inequality arrow by CardinalsToCardinalities. Compare the actual cardinal denotations. | fun.cardinals.to_cardinalities is Cardinals-owned; no duplicate ordering based on wire tags. |
| @0 | On finite, ℵ₀ and the continuum expression in Cardinals@1, compare ≤,<,= using the actual cardinal order. Finite nonempty meet/join are minimum/maximum, empty join zero; return actual universal inequalities. Finite-cardinal observation is the inverse of the order isomorphism from ℕ onto the finite-cardinal subposet. | Cardinal order and finite-cardinal comparison. |
| @0 | Addition and multiplication act monotonically on the two cardinal variables. Exponentiation is monotone in the base and in the exponent for nonempty base. Return induced inequalities on the admitted finite/countable arithmetic domain. | Mathlib Cardinal order/arithmetic; use actual injection-induced comparisons. |

## Version 0

Use Foundation/Cardinality: the thin category on Cardinal with an arrow k -> l precisely when k <= l. The functor fun.cardinals.to_cardinalities maps discrete cardinal objects/equality arrows to that order. On finite values, aleph0 and the specified continuum expression, compute the declared comparison where demanded and retain the actual selected inequality arrow. The formal category and its equality/order evidence do not come from an engine infinity sentinel.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
