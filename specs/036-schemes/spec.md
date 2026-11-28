# Schemes category implementation

Category: `cat.schemes`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Spec(R)∈Ob(Schemes) for R∈Ob(CommutativeRings); for φ:R⟶_CommRing S, Spec.map(φ):Spec(S)⟶_Schemes Spec(R), the action of the actual contravariant Spec functor. Use formal interpretation for the selected affine placements. | obj.schemes.spec_base and actual Mathlib Spec functor. Expose the map action where demanded; formal placement uses Lean, with no fabricated leaf call. |

## Version 0

The declared affine Spec constructions of the selected polynomial/commutative ring parents, with actual contravariant morphism action where selected. Use Algebra/Schemes and obj.schemes.spec_base; retain the selected coordinate ring and map. The existing affine scheme typing judgments are formal. Expose native affine computations only for actual declared computational obligations, not an ad hoc scheme representation for formally settled questions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
