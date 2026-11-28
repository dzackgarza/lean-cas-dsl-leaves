# Semirings category implementation

Category: `cat.semirings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | naturals() → Semirings; numeral(S,n:ℕ) → 1→U(S); add(S,x,y),mul(S,x,y) → U(S); pow(S,x,n:ℕ) → U(S). | obj.semirings.naturals, num.semirings, op.semirings.add, op.semirings.mul, op.semirings.pow. |
| @0 | toMonoid(S),toMonoid(f); forget(S),forget(f); selected carrier comparison (and inverse). | fun.semirings.monoid, fun.semirings.forget, cell.semirings.carrier. Use selected additive/multiplicative units. |
| @0 | semiringMap(S,T,f;preserves +,×,0,1) → Hom(S,T); application/composition/equality at the admitted exact maps. | Actual semiring morphism type; constructor/admission at formal owner. Extend these operations along later ring-to-semiring actions. |

## Version 0

Natural numbers and the selected semiring views of integer, rational and finite residue rings. Use num.semirings, obj.semirings.naturals, op.semirings.add/mul/pow, fun.semirings.forget and fun.semirings.monoid, with cell.semirings.carrier. Retain additive/multiplicative monoid structures and their actual identities and morphism actions. A nonnegative numeral is its admitted unit-sum map, and a natural power uses the selected multiplication. Extend these same interfaces to the selected later ring parents by the actual declared actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
