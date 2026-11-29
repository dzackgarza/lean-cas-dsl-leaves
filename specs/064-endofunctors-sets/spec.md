# Endofunctors of Sets

Category: `cat.endofunctors_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

Basic functorial operations are the subject of the DSL. Depends on Sets@0–2, Arrows/Core and generic category constructors; a particular functor uses the corresponding category-local native operations.

**Concrete native-source demand.** [test_construction_functors.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) and the independent [finite-functor-actions-v1.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-functor-actions-v1.cas): Contravariant precomposition, covariant postcomposition, actual powerset preimage/direct image and singleton naturality.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects are endofunctors F:Sets→Sets and maps are natural transformations η:F⇒G. Evaluate F at X and f:X→Y, and η at X; keep the naturality square G(f)η_X=η_YF(f). Identity, composition of transformations, and composition of functors are the actual operations. | ctor.functor_category, cat.endofunctors_sets; Catalogue/Constructors and ConstructorRegistration. |
| @0 | For the selected F,G form their pointwise products/coproducts, with projections/injections and mediators defined componentwise. For natural α,β, compute horizontal composition by whiskering with the actual functor actions, and vertical composition by component composition. | Ordinary functor category pointwise constructions, selected generic action and comparison; no arbitrary functor enumeration. |
| @0 | Retain the actual natural unit/counit of admitted free/forget and power/evaluation constructions with their source and target functors. Apply at selected objects and maps; triangle/naturality laws are formal. | Actual formal adjunction and transformation declarations in FOUNDATIONS; no new backend proof objects. |
| @0 | For each fixed A the right adjoint (−)^A is an endofunctor. Its joint dependence on A and B is the function-object bifunctor (−)^(−):Sets^op×Sets→Sets sends (A,B) to B^A, and (u:A′→A,v:B→B′) to h↦v∘h∘u. Currying is the adjunction (−×A)⊣(−)^A, with actual unit x↦(a↦(x,a)), counit evaluation and both transposes. The inverse-image power-set action is contravariant; the direct-image power-set action is covariant. The singleton maps define a natural transformation id⇒𝒫_direct, with component x↦{x}; retain the actual square on every supplied finite map. | Native construction-functor and singleton-naturality source; actual categorical exponentials, image and preimage maps. |

## Version 0

Selected functors built from identity, constant, finite-index power, finite product and coproduct of functors, List and admitted finite-subset functors. Evaluate at actual finite sets and selected named domains and maps where defined. Natural transformations are the actual declared component families, not arbitrary function graphs across an enumeration of all sets.
