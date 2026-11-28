# Fields category implementation

Category: `cat.fields`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℚ as a field object; for p∈ℕ with Nat.Prime p the actual prime residue field ZMod p∈Ob(Fields). Classifier forget:Fields⥤CommutativeRings on objects and actual field homomorphisms. | obj.fields.rationals, obj.fields.prime_residues, clf.commutative_rings.field. |
| @0 | For K∈Ob(Fields), the selected unit domain U(K)^×; inversion is the Groups inverse map on the actual units group, and its composite with the inclusion gives U(K)^×⟶U(K). Division is divide:U(K)×U(K)^×⟶U(K). The nonzero-element refinement uses its actual unit admission. | op.groups.inverse and mor.sets.divide through declared units/field actions. If nonzero-to-unit admission is needed, expose the existing field construction; no division by zero. |
| @1 | The selected F9x and F9y field refinements of the two actual quotient rings, with their admitted isomorphism in Fields and both actual directions. Constants and generator actions follow the actual underlying ring maps. | clf.commutative_rings.field and cmp.f9.translation; comparison belongs to CommutativeRings, field evidence is actual. |
| @2 | ℝ,ℂ as actual field objects; extend selected arithmetic, unit inversion/division and actual field maps to exact algebraic points in their carriers. | obj.fields.reals, obj.fields.complexes; selected coefficient/inclusion maps and same ring/units interfaces. |

## Version 0

The rational field and prime-residue fields with actual primality evidence (Fields, PrimeResidueFields and clf.commutative_rings.field). Exact addition/multiplication/inverses and division on admitted nonzero inputs; retain the corresponding ring, actual numerator/denominator and quotient/inclusion maps. A nonprime residue ring is not a field merely because a particular element is invertible.

## Version 1

The selected distinct finite-field presentations F9x and F9y, actual generator images and nonidentity comparison maps, including both inverse compositions and coefficient compatibility. Use the existing registered presentation declarations; do not identify two fields or their generators solely by order.

## Version 2

The actual real and complex fields (obj.fields.reals/complexes), with supported exact algebraic points, selected inclusion and algebraic root/embedding data. Reuse exact algebraic arithmetic and actual unit/inverse and comparison interfaces. This is an executable domain inside R and C, not a claim that arbitrary reals/complexes admit finite exact representations or decidable equality. Symbolic analytic expressions use their separately admitted Sets interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
