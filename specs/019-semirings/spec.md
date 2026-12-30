# Semirings category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.semirings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catsemirings-semirings) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [algebra-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/category-versions/algebra-v0.cas), [rx05-carrier-diamond.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx05-carrier-diamond.cas). Required closure: Both additive and multiplicative structural routes; [012-monoids](../012-monoids/spec.md) and [018-additive-commutative-monoids](../018-additive-commutative-monoids/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | ℕ as the declared Semirings object. For S∈Ob(Semirings), k∈ℕ, numeral_{S,k}:1⟶U(S), add_S,mul_S:U(S)×U(S)⟶U(S), pow_{S,k}:U(S)⟶U(S) (the actual fixed-exponent family). | obj.semirings.naturals, num.semirings, op.semirings.add, op.semirings.mul, op.semirings.pow. **Original source demand:** `obj.semirings.naturals`: [comprehension.even_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L63); `num.semirings`: [comprehension.even_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L63); `op.semirings.add`: [ellipses.evens](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/ellipses.cas#L11); `op.semirings.mul`: [comprehension.even_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L63); `op.semirings.pow`: [ellipses.even_square](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/ellipses.cas#L21). |
| @0 | The functors Semirings⥤Monoids and Semirings⥤Sets, with their actual object/morphism actions and the registered natural carrier comparison and inverse. | fun.semirings.monoid, fun.semirings.forget, cell.semirings.carrier. Use selected additive/multiplicative units. **Original source demand:** `fun.semirings.forget`: [comprehension.even_card](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/finite_sets.cas#L63); `fun.semirings.monoid`: [differentials.degree](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/differentials.cas#L10). |
| @0 | For S,T∈Ob(Semirings), a map f:U(S)⟶U(T) preserving +,×,0,1 determines the actual arrow S⟶_Semirings T. Application via U(f) to points, composition and extensional equality on admitted maps. | Actual semiring morphism type; constructor/admission at formal owner. Extend these operations along later ring-to-semiring actions. |
| @0 | For semiring S, the unique map ℕ→S sends n to the sum of n copies of one. Use the selected commutative additive fold and ordered multiplicative fold, multiplication distributing over arbitrary finite sums. On finite tables decide zero/unit, additive and multiplicative laws and compatibility as actual classifier predicates; preserve both operation roles. | FOUNDATIONS §§8,12; actual semiring numeral and operations. |

## Version 0

Use the actual two selected operation roles and their coherent finite-arity extensions, with the chosen identities and distributivity cells. A product-type signature alone does not admit a variadic call.

Natural numbers and the selected semiring views of integer, rational and finite residue rings. Use num.semirings, obj.semirings.naturals, op.semirings.add/mul/pow, fun.semirings.forget and fun.semirings.monoid, with cell.semirings.carrier. Retain additive/multiplicative monoid structures and their actual identities and morphism actions. A nonnegative numeral is its admitted unit-sum map, and a natural power uses the selected multiplication. Extend these same interfaces to the selected later ring parents by the actual declared actions.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
