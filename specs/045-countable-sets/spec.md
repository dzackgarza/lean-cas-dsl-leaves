# Countable sets category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.countable_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/sets.cas), [enumeration.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/enumeration.cas). Required closure: the [finite classifier-action control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/countable-actions-v0.cas) uses Sets@0/1 (maps/product respectively), FiniteSets@0, the finite part of EnumeratedSets@0 and Cardinals@0. Extend to the named finite and countably infinite carriers and their finite powers/products in Sets@2 and Cardinals@1 without selecting a ranking.

**@1.** The polynomial and actual finite-dimensional module carrier continuations of N26 and B0 use Sets@3 and the corresponding ordinary scalar/module interfaces; the cardinal target remains Cardinals@0/1. The original N26 finite and named-power observations are still due at @0.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets) with Countable X, the admitted CountableSets object retains X and its actual countability evidence. Its forget functor to Sets returns X and the actual underlying map. | clf.sets.countable and classifier forget; actual countability hypothesis. |
| @0 | FiniteSets⥤CountableSets and EnumeratedSets⥤CountableSets are the declared source-owned functors on objects and maps; no chosen enumeration follows from Countable X. On every supported pair of endpoints the Hom is the full underlying function Hom, including constant and noninjective maps; the inclusion into Sets is fully faithful. Compose and compare the actual functions. | fun.sets.finite_to_countable, fun.sets.enumerated_to_countable, whose actions belong to their respective source categories. Countability supplies no chosen enumeration. |
| @0 | Cardinality uses Core(Sets)⥤Disc(Cardinal) on the actual forgotten carrier, returning an object of Cardinals. | meth.cardinality via declared underlying action. |
| @0 | Distinguish the known finite and countably infinite named carriers using their actual cardinal comparison; chosen countable presentations are separate from countability evidence. | sets.cas; spike/enumeration.cas N26. |
| @0 | A finite product of admitted countable carriers is countable, including empty factors and the nullary product. Refine the actual selected set product and forget its actual legs and mediators, without choosing an encoding. Finite powers of ℚ have cardinal 1 at exponent zero and ℵ₀ at positive finite exponent. | Existing countable classifier, countability of finite products and selected set constructions; no independent product algorithm. |
| @1 | Extend to ℚ[x] and the specified countable coefficient polynomial carriers and actual finite-dimensional modules over countable scalars. Use the admitted native polynomial carrier and the selected module-to-carrier comparison; the zero module is a singleton and a positive-dimensional ℚ-vector space is countably infinite. | spike/enumeration.cas N26; formed.card.* B0; actual Countable instances and cardinal comparison. |

## Version 0

Finite labeled carriers and all their supplied finite graph maps come first; check the two source functors and the forgetful comparison on a noninjective composite, and both forgotten mediator equations of the selected finite product. The named ℕ, ℤ, ℚ and finite residue carriers, and their admitted finite products, extend this same interface at Sets@2; exercise mixed-products-v2.cas and the named-power portions of N26. No later polynomial or module computation gates these actions.

## Version 1

Execute the polynomial and actual module-carrier cases of N26 and B0. Countability is a property, not a selected encoder, not a test for infinity and not a native representation. In the later real-scalar domain reject countable refinement of ℝ while admitting the rank-zero real carrier through its actual singleton comparison; the original #10 ranking and inspection obligations remain separate.
