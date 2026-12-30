# Monoids category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.monoids`. **Original source demand:** `cat.monoids`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22).

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catmonoids) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas), [composed.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/composed.cas), [fractions.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/fractions.cas). Required closure: Unit and powers on [011-semigroups](../011-semigroups/spec.md); unit group output in [013-groups](../013-groups/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

The independent [free-algebraic-constructions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/free-algebraic-constructions-v0.cas) exercises the corresponding free, product and quotient domain; the native-source demand and actual implementation comparisons are in [research.md](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), m:X×X⟶X and u:1⟶X satisfying associativity and both identity equations, construct the actual MonCat object. For M,N∈Ob(Monoids), f:U(M)⟶U(N) with product/unit preservation determines M⟶_Monoids N. | Actual MonCat structure; required constructor exposure on supplied finite tables. |
| @0 | For M∈Ob(Monoids), mul_M:U(M)×U(M)⟶U(M), one_M:1⟶U(M); toSemigroup:Monoids⥤Semigroups on actual objects and arrows. | op.monoids.mul, op.monoids.one, fun.monoids.semigroup. **Original source demand:** `fun.monoids.semigroup`: [reconstructed_extensions_20261024.complete.lift.whole_formed_equation](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx-lift-prescribed-stages.cas#L22); `op.monoids.mul`: [reconstructed_extensions_20261024.complete.rx03.inverse_product](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx03-cyclic-automorphisms.cas#L40); `op.monoids.one`: [reconstructed_extensions_20261024.complete.rx03.fourth_power](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx03-cyclic-automorphisms.cas#L46). |
| @0 | The natural-power map power_M:U(M)×ℕ⟶U(M) belongs to the declared Sets morphism; evaluate it at the selected monoid. | mor.sets.monoid_power is Sets-owned; no separate incompatible power. |
| @0 | Units:Monoids⥤Groups, M↦the group of units M^× with multiplication and inverse of units, f↦Units.map(f). Retain actual unit values and the Sets inclusion U(Units(M))↪U(M). | fun.monoids.units, meth.units; actual selected unit predicate/object and map of Algebra/Units. The group result has no arbitrary inverse for nonunits. **Original source demand:** `fun.monoids.units`: [units.rationals.three_inverse](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L9); `meth.units`: [units.rationals.three_inverse](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/category-versions/b0-required-positives.cas#L9). |
| @0 | Use the selected monoid multiplication and unit for finite ordered products and natural powers, including empty product one. A monoid homomorphism preserves this fold. | ring arithmetic, factorization and powers; coherence of the selected structure. |
| @0 | The unit lift over x∈U(M) retains the point x and its two-sided inverse. Compute inverse or membership in the admitted unit domain, including selected scalar and square matrix rings; a unit is not merely a nonzero element in a general monoid. | units.rationals.three_inverse (B0); fractions.cas; inverses.cas; groupOfUnits. |
| @0 | For the admitted finite table with its selected unital associative multiplication, compute actual finite product and equalizer with operations obtained from the factors' public operations (componentwise for products and restricted along the equalizer inclusion), together with their projections/inclusion and mediators. A morphism is a point of the mapping object of all operation-preserving maps; on finite tables decide the defining equations on the complete domain. Generated subobjects are least subsets closed under the selected operations (including the nullary operations when present). For a compatible equivalence relation form the quotient with descended operations and universal map; retain the actual projection. | Ordinary algebraic structures and operation-preserving maps; Sage CartesianProducts/Subobjects/Quotients and the actual formal universal construction, with the additive/multiplicative role kept distinct. |
| @0 | For finite S, F_Mon(S) is the free monoid with carrier List(S), concatenation and empty word. Hom_Mon(F_Mon(S),M) ≃ Hom_Sets(S,U(M)) by generator restriction and ordered product including the empty product. Retain the unit, counit and relabeling map; the inclusion of nonempty words is the free-semigroup comparison, not a unit-preserving map from a semigroup with a fabricated unit. F_Mon(∅) is the trivial monoid. | Actual FreeMonoid and universal lift, with List(S) realization; [GAP FreeMonoid](https://docs.gap-system.org/doc/ref/chap51.html). |

## Version 0

Include the specified free object on a finite selected generator index and its defining generator, evaluation and map actions. These are native basic construction domains, not enumeration of an infinite object.

Selected finite tables and exact scalar monoids, including the finite integer localizations of CommutativeRings@0, actual multiplication, unit, natural powers, unit groups and homomorphism action. The square-matrix unit domain is admitted together with the actual inverse operation.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
