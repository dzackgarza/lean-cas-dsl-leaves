# Torsors for a selected group

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category family: `Torsors(G)`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native research](research.md). Use the actual full subcategory of Fun(BG,Sets); this is a mathematical family, not an asserted catalogue ID.

## Workload and dependency closure

[Native torsor source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_g_sets_torsor_archive.sage), [independent group-actions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/group-actions-v0.cas). Depends on the actual group and group action interfaces, finite graph maps and core isomorphisms. The source requires the regular C₃ action and transporter, and compares the actual mapping objects to those of the trivial action.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A left G-torsor is a nonempty G-set X for which G×X→X×X, (g,x)↦(x,gx), is an isomorphism. Its inverse retains x and the unique transporter τ(x,y)∈G. Its morphisms are equivariant maps; any such map between torsors is an isomorphism since choosing x identifies both torsors with the regular action by g↦gx and g↦g f(x). | The full property classifier of Fun(BG,Sets), actual action, comparison and mapping objects. |
| @0 | τ(x,y) is the group projection of the inverse action comparison, with τ(x,x)=e and τ(y,z)τ(x,y)=τ(x,z). A selected x gives the actual equivariant isomorphism G≅X, g↦gx, with inverse y↦τ(x,y); nonemptiness does not select x. | The defining action isomorphism and actual choice of point. |
| @0 | A supplied equivariant f:X→Y of torsors transports the comparison and transporter: τ(f(x),f(y))=τ(x,y) by equivariance and uniqueness. The evaluation map Hom_G(X,Y)→Y at any selected x is a bijection; its inverse sends y to (g x↦g y). | Actual mapping object and core actions, not a numerical count alone. |

## Version 0

Finite explicitly admitted groups and nonempty finite labeled free transitive actions. Compute the selected regular action, its torsor refinement, equivariant maps and the actual comparison in both directions. No general group action search or implicit basepoint choice. The property requires the actual action comparison to be invertible, not simply transitivity. Reject the restricted regular C₂ action along C₄→C₂: its stabilizer at each point is {0,2}, and each transporter fibre has two elements. The empty action is not a torsor even though its action comparison is an isomorphism of empty sets. Preserve the original regular C₃ acceptance and use the restricted-action control at Fun(BG,Sets)@0.
