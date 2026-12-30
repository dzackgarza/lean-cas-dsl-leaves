# Endofunctors of Sets

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.endofunctors_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic functorial operations are the subject of the DSL. @0 co-develops with Sets@0/1 and the generic functor-category, arrow and diagram constructors on finite values. @1 co-develops with Sets@2 for List and the specified named-carrier actions. A particular functor consumes the corresponding category-local native operations; neither version demands a completed unrelated category.

**Concrete native-source demand.** [test_construction_functors.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) and the independent [finite-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-functor-actions-v1.cas): Contravariant precomposition, covariant postcomposition, actual powerset preimage/direct image and singleton naturality.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects are endofunctors F:Sets→Sets and maps are natural transformations η:F⇒G. Evaluate F at X and f:X→Y, and η at X; keep the naturality square G(f)η_X=η_YF(f). Identity, composition of transformations, and composition of functors are the actual operations. | ctor.functor_category, cat.endofunctors_sets; Catalogue/Constructors and ConstructorRegistration. |
| @0 | For every family of endofunctors indexed by a set, including the empty family, form their pointwise products/coproducts, with projections/injections and mediators defined componentwise. For natural α,β, compute horizontal composition by whiskering with the actual functor actions, and vertical composition by component composition. | Ordinary functor category pointwise constructions, selected generic action and comparison; no arbitrary functor enumeration. |
| @0 | Retain the actual unit/counit of the finite product/exponential adjunction on Sets with its source and target functors. Apply at selected objects and maps; triangle/naturality laws are formal. Adjunctions with a different source or target category belong to the corresponding functor categories, not to End(Sets) by default. | Actual formal adjunction and transformation declarations in FOUNDATIONS; no new backend proof objects. |
| @0 | For each fixed A the right adjoint (−)^A is an endofunctor. Its joint dependence on A and B is the function-object bifunctor (−)^(−):Sets^op×Sets→Sets sends (A,B) to B^A, and (u:A′→A,v:B→B′) to h↦v∘h∘u. Currying is the adjunction (−×A)⊣(−)^A, with actual unit x↦(a↦(x,a)), counit evaluation and both transposes. The inverse-image power-set action is contravariant; the direct-image power-set action is covariant. The singleton maps define a natural transformation id⇒𝒫_direct, with component x↦{x}; retain the actual square on every supplied finite map. | Native construction-functor and singleton-naturality source; actual categorical exponentials, image and preimage maps. |
| @1 | Extend evaluation and composition to the selected List functor, its actual unit, join and invertible reversal, including their component maps and whiskerings; admit finite-source graph maps to the selected named carriers of Sets@2 and the List action on those supplied points. Other named-carrier functor actions are admitted precisely on the declared Sets@2 computational forms (in particular, affine integer image/preimage still requires Sets@4). Pointwise constructions extend only on the domains supported by the corresponding Sets operations. | fun.sets.list, cell.sets.list.unit, cell.sets.list.join, cell.sets.list.reverse; Foundation/ListFunctor. |

## Version 0

Selected functors built from identity, constant (finite value), finite-index power, finite product and coproduct of functors, and admitted finite-subset functors. Evaluate at actual finite sets and maps; every demanded component has finite source and target. The functors themselves have domain Sets, not FiniteSets, and their laws hold on that domain. Natural transformations are the actual declared component families, not arbitrary function graphs across an enumeration of all sets. Execute [finite-endofunctors-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-endofunctors-v0.cas) alongside the existing finite variance controls.

## Version 1

With Sets@2, the formal List(X) is a set of all finite lists (infinite for nonempty X). Compute on supplied finite sequences, including nested lists, without enumerating their parent; apply actual maps and components with retained endpoints. Unit sends x to [x], join concatenates, reversal is its own inverse. Extend the @0 constructors wherever the corresponding Sets@2 computational domains admit their demanded components; do not promise arbitrary map equality or enumeration on infinite carriers. Execute [list-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/list-functor-actions-v1.cas).
