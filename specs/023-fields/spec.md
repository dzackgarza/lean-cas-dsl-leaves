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
| @0 | For K a field, its nonzero subtype K^* compares with its units by a unique lift; division a/b and negative powers use the actual inverse at b∈K^*. Field homs are unital ring maps (hence injective for nonzero fields), acting on nonzero points and inverse. Determine characteristic via its integer coefficient ideal. Prime field is the image of ℚ for characteristic zero or ℤ/p for prime characteristic, with actual inclusion. | Field refinement, units and coefficient maps; actual prime-field construction. |
| @0 | For a finite field presentation, finite underlying set, cyclic multiplicative unit group and actual element orders through Groups; finite-field arithmetic and polynomial evaluation on actual field points. In a finite field, Frobenius x↦x^p is a field automorphism; retain actual inverse (x↦x^{p^{d−1}} on size p^d).  | Actual characteristic and field hom; finite cardinal comparison. |
| @1 | The selected F9x and F9y field refinements of the two actual quotient rings, with their admitted isomorphism in Fields and both actual directions. Constants and generator actions follow the actual underlying ring maps. | clf.commutative_rings.field and cmp.f9.translation; comparison belongs to CommutativeRings, field evidence is actual. |
| @1 | For field K and monic irreducible p∈K[x], extension L=K[x]/(p) has actual K-algebra structure and generator α. Compute elements in the finite basis 1,α,…,α^{deg p−1}, multiplication by reduction, actual field embeddings defined by compatible roots in target fields, and chosen inverse comparisons for equal-degree isomorphic finite fields. Extension degree is cardinal rank of L as K-module. For finite extensions compute trace/norm via multiplication endomorphism on that module (trace/det), minimal polynomial from the monic generator of the kernel of evaluation K[x]→L.  | Algebras, Ideals, Modules rank and intrinsic linear invariants; actual finite field presentation. |
| @2 | ℝ,ℂ as actual field objects; extend selected arithmetic, unit inversion/division and actual field maps to exact algebraic points in their carriers. | obj.fields.reals, obj.fields.complexes; selected coefficient/inclusion maps and same ring/units interfaces. |
| @2 | For exact algebraic points, retain the field embedding and minimal polynomial over the admitted base, chosen algebraic root/isolating data and its comparison to another presentation. Arithmetic and equality use those actual field points. For real algebraic points use the selected order; complex conjugation is its specified field automorphism, while sqrt is a branch-selected operation, not a ring morphism.  | Actual algebraic extension presentation and selected embeddings into ℝ,ℂ; Sets analytic observations. |

## Version 0

The rational field and prime-residue fields with actual primality evidence (Fields, PrimeResidueFields and clf.commutative_rings.field). Exact addition/multiplication/inverses and division on admitted nonzero inputs; retain the corresponding ring, actual numerator/denominator and quotient/inclusion maps. A nonprime residue ring is not a field merely because a particular element is invertible.

## Version 1

The selected distinct finite-field presentations F9x and F9y, actual generator images and nonidentity comparison maps, including both inverse compositions and coefficient compatibility. Use the existing registered presentation declarations; do not identify two fields or their generators solely by order.

## Version 2

The actual real and complex fields (obj.fields.reals/complexes), with supported exact algebraic points, selected inclusion and algebraic root/embedding data. Reuse exact algebraic arithmetic and actual unit/inverse and comparison interfaces. This is an executable domain inside R and C, not a claim that arbitrary reals/complexes admit finite exact representations or decidable equality. Symbolic analytic expressions use their separately admitted Sets interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
