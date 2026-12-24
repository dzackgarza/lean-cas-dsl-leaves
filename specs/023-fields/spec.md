# Fields category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.fields`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catfields-fields) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [fractions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/fractions.cas), [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Actual nonzero/unit lift, inverse and selected integer/prime residue coefficient maps; [012-monoids](../012-monoids/spec.md) and [022-commutative-rings](../022-commutative-rings/spec.md)@0.

**@1.** [rx07-f9-transport.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx07-f9-transport.cas), [fixed B0 positives](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/tests/acceptance/b0-required-positives.cas.proposed). Required closure: Two actual quotient presentations, coefficient and generator maps and inverse comparison; [022-commutative-rings](../022-commutative-rings/spec.md)@1.

**@1 (rational quadratic presentation).** The selected ℚ(i) in [ordinary-structured-algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/42f28ff/tests/category-versions/ordinary-structured-algebra-v0.cas) supplies the independent handedness control for Bimod(R,S)@0. It needs exact field arithmetic and its actual conjugation map, not the real/complex embedding domain of @2.

**@2.** [exact-algebraic.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/exact-algebraic.cas), [factorization.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/factorization.cas). Required closure: Actual algebraic point embeddings and branches; [001-sets](../001-sets/spec.md)@4, [020-rings](../020-rings/spec.md)@2.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℚ as a field object; for p∈ℕ with Nat.Prime p the actual prime residue field ZMod p∈Ob(Fields). Classifier forget:Fields⥤CommutativeRings on objects and actual field homomorphisms. | obj.fields.rationals, obj.fields.prime_residues, clf.commutative_rings.field. **Original source demand:** `clf.commutative_rings.field`: [reconstructed_extensions_20261024.complete.lift.formed_arrow_action](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L14); `obj.fields.prime_residues`: [reconstructed_extensions_20261024.complete.rx05.addition](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx05-carrier-diamond.cas#L45); `obj.fields.rationals`: [reconstructed_extensions_20261024.complete.lift.formed_arrow_action](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L14). |
| @0 | For K∈Ob(Fields), the selected unit domain U(K)^×; inversion is the Groups inverse map on the actual units group, and its composite with the inclusion gives U(K)^×⟶U(K). Division is divide:U(K)×U(K)^×⟶U(K). The nonzero-element refinement uses its actual unit admission. | op.groups.inverse and mor.sets.divide through declared units/field actions. If nonzero-to-unit admission is needed, expose the existing field construction; no division by zero. |
| @0 | For a selected nonzero field point use the actual unit lift and evaluate division/inversion through it; field homomorphisms preserve those operations. | fractions.cas; B0 rational unit inverse; RX05. |
| @1 | The selected F9x and F9y field refinements of the two actual quotient rings, with their admitted isomorphism in Fields and both actual directions. Constants and generator actions follow the actual underlying ring maps. | clf.commutative_rings.field and cmp.f9.translation; comparison belongs to CommutativeRings, field evidence is actual. |
| @1 | For the selected monic irreducible polynomial quotient presentations retain the structure map, generator class and actual coefficient representation. The two F9 presentations are compared by the specified generator substitution with its inverse; apply both maps to the complete coefficient and generator data. | RX07; B0 proposed presentations.f9.*; actual registered quotient-comparison cell. |
| @1 | For the selected rational quadratic presentation K=ℚ[t]/(t²+1), retain its coefficient inclusion, generator i and conjugation automorphism σ with σ(i)=−i, σ²=id. Use the exact field operations and actual selected field map on the quotient. | The monic polynomial t²+1 has no rational root since a rational square is nonnegative; hence it is irreducible of degree two. Substitution t↦−t preserves the relation and is involutive. Establish these typed field declarations at the formal owner. |
| @2 | ℝ,ℂ as actual field objects; extend selected arithmetic, unit inversion/division and actual field maps to exact algebraic points in their carriers. | obj.fields.reals, obj.fields.complexes; selected coefficient/inclusion maps and same ring/units interfaces. |
| @2 | For admitted exact real/complex algebraic points use algebraic coefficient presentations and their actual selected embeddings. Conjugation and the other operations are defined on the actual target. Distinguish the unqualified square relation/root object from a branch-selected square-root operation: for real inputs the ordinary nonnegative square root is the partial inverse on ℝ_{≥0}; over ℂ the square relation at z has root multiset/fibre (for z=−3, the two simple roots ±i√3), while any complex branch selection is explicit mathematical data carrying its branch and embedding choice and dependent notation, not a default. | spike/exact-algebraic.cas; Sets@4 corrected radical semantics and formal owner. |

## Version 0

The rational field and prime-residue fields with actual primality evidence (Fields, PrimeResidueFields and clf.commutative_rings.field). Exact addition/multiplication/inverses and division on admitted nonzero inputs; retain the corresponding ring, actual numerator/denominator and quotient/inclusion maps. A nonprime residue ring is not a field merely because a particular element is invertible.

## Version 1

The selected distinct finite-field presentations F9x and F9y, actual generator images and nonidentity comparison maps, including both inverse compositions and coefficient compatibility. Use the existing registered presentation declarations; do not identify two fields or their generators solely by order. Include the finite-dimensional rational quadratic presentation ℚ(i) and its actual conjugation for the early handed-module workload. Do not require general algebraic embeddings or the full real/complex arithmetic of @2.

## Version 2

The actual real and complex fields (obj.fields.reals/complexes), with supported exact algebraic points, selected inclusion and algebraic root/embedding data. Reuse exact algebraic arithmetic and actual unit/inverse and comparison interfaces. The unqualified radical relation/root multiset and any separately authorized branch-selected root operation with its branch/embedding choice data and dependent notation follow the corrected Sets@4/formal-owner semantics; do not substitute a totalized Real.sqrt or principal complex branch as the default. This is an executable domain inside R and C, not a claim that arbitrary reals/complexes admit finite exact representations or decidable equality. Symbolic analytic expressions use their separately admitted Sets interfaces.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.

The structural forget edge used by the original source routes is forget[clf.commutative_rings.field]; it is the selected classifier projection, not a further native operation or an independent object search. **Original source demand:** `forget[clf.commutative_rings.field]`: [reconstructed_extensions_20261024.complete.lift.formed_arrow_action](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L14).
