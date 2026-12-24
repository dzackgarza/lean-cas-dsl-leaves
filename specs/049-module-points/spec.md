# Module points category interface

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.module_points`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [rx06-reindexing.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx06-reindexing.cas), [rx10-fixed-execution-question.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx10-fixed-execution-question.cas). Required closure: Actual module point and carrier/scalar projection; [025-modules-r](../025-modules-r/spec.md) and [026-modules-total](../026-modules-total/spec.md).

**@1.** [differentials.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/differentials.cas), RX-LIFT. Required closure: Actual module point and carrier/scalar projection; [025-modules-r](../025-modules-r/spec.md) and [026-modules-total](../026-modules-total/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Let U:TotalModules⥤Sets be the declared underlying functor. ModulePoints=Elements(U), objects ((R,M),x:1⟶U(R,M)). A morphism over f:(R,M)⟶_TotalModules(S,N) is the actual element-category arrow with U(f)∘x=y. Projection:Elements(U)⥤TotalModules acts on objects and these arrows. | Actual elements construction over total module underlying functor and fun.module_points.projection. Preserve selected point and scalar ring. |
| @0 | At fixed R, a module point x:*→U(M) corresponds to linear map x̃:R→M, r↦rx. The actual equivalence evaluates at 1 and extends by linearity. A map of module points over f sends x by U(f), equivalently f∘x̃=x̃′ (over a base map q use its semilinear comparison). Compute that equation on the actual selected point and map.  | FOUNDATIONS §13.3,90; actual regular-module corepresentability and elements category. |
| @0 | Within the fibre over M, zero, addition, negation and scalar action use the actual module operations on its points. For finite family a:S→U(M), assemble its actual linear extension F_R(S)→M via the free-module adjunction, retaining its evaluation on generators. Equality of points in the fibre is equality of the generalized maps, not equality of unrelated module labels. | Mod_R and FreeCover@0; actual point operations, not addition of arbitrary elements-category objects. |
| @1 | Extend Elements(U) and its projection to selected polynomial/integral/formed carrier points with their actual selected modules and scalar base. | Same elements construction; scalar action remains in Modules, not an independent point operation. |
| @1 | For actual quotient or subobject points, compute image under inclusion/projection; lift a point through the selected map using its actual fibre, with full solution relation. For formed carrier points preserve the actual form projection; evaluate its pairing using the selected form map, not a separately inferred form.  | Module-arrow fibres and actual formed carrier action. |

## Version 0

ConstructorRegistration: Constructed.ModulePoints, the actual elements construction over the module underlying-set functor and fun.module_points.projection. Use selected module, scalar base and point when demanded; ordinary scalar and linear-map application remain in their registered owners.

## Version 1

Extend to the selected polynomial and exact integral/formed carrier points of Modules@1; retain actual module, base and point in the selected element construction and projection.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
