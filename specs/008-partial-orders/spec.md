# Partial Orders category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.partial_orders`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [rx01-selected-orders.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx01-selected-orders.cas). Required closure: Explicit finite relation tables and monotone maps; [001-sets](../001-sets/spec.md) finite maps, products, selected diagrams and quotients. Co-develop the ordinary/reversed Fin specializations with LinearOrders@0; arbitrary partial orders do not depend on linear orders.

**@1.** [numbers.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/numbers.cas), [exact-algebraic.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/exact-algebraic.cas). Required closure: Exact scalar comparison on the selected order; [020-rings](../020-rings/spec.md), [023-fields](../023-fields/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), relation le:X×X⟶Ω with reflexivity, transitivity and antisymmetry, construct the corresponding PartOrd object P, admitting the exact supplied reflexive relation rather than silently taking its transitive closure. For P,Q∈Ob(PartialOrders), monotone f:U(P)⟶U(Q) denotes the actual morphism P⟶_PartialOrders Q. Forget:PartialOrders⥤Sets. | PartOrd, fun.partial_orders.forget; required constructor/morphism exposure for explicitly supplied relation tables; formal laws. |
| @0 | For P∈Ob(PartialOrders), le_P:U(P)×U(P)⟶Ω is its selected partial-order relation. | op.partial_orders.le; finite selected relation, not host ordering. |
| @0 | For a supplied monotone map preserve the selected order relation. For a supplied order isomorphism retain its actual monotone inverse. | RX01; order-forgetful and actual comparison actions. |
| @0 | On finite P compute upper and lower bound subobjects of a finite family and the actual least upper/greatest lower bound when it exists (including the empty family); distinguish a proved absence from an unsupported computation. Opposite order acts on the same underlying maps; an induced subposet along a selected carrier mono j:S→U(P) has the pulled-back relation and its monotone inclusion, with the unique monotone factor for any monotone h into P landing in j(S). Order embeddings are injective monotone maps reflecting order, and order isomorphisms are surjective embeddings with their actual inverse. Finite limits retain the selected set limit with componentwise order and actual monotone legs/factors. Mapping objects of monotone maps retain actual maps, including noninjective maps; an order isomorphism includes its monotone inverse. | PartOrd, actual IsLUB/IsGLB predicates and finite order structure; Sage poset constructions. |
| @0 | Colimits of posets over every small diagram: from the selected colimit of the underlying sets, take the preorder generated by the images of the diagram relations, quotient by mutual comparability, and order the classes by the induced relation. Retain the composite cocone and the unique monotone factors. Includes coproducts, coequalizers and pushouts; the colimit of the empty diagram is the empty order. (The singleton order is terminal; it is the limit of the empty diagram and belongs to the limit construction.) Finiteness of the diagram and of its orders is a condition only on the version-0 computation, which obtains the generated preorder by a finite reachability search. | Actual finite diagram colimit and posetal reflection construction with their comparison maps; use finite Sets@1 and the finite quotient interface. |
| @1 | Extend le_P and forgetful map actions to the partial orders obtained from the selected natural, integer, rational and real-algebraic linear-order domains. | Same declared partial-order comparison; use selected linear-order refinement and actual coefficient maps. |

## Version 0

Finite labeled carriers with supplied partial order relation, including the orders underlying FinOrder and ReverseFinOrder. Foundation/PowerSets: fun.partial_orders.forget and op.partial_orders.le; preserve actual order and monotone maps, not the engine's sort order. A selected reflexive/transitive/antisymmetric relation comes with its formal evidence. The forgetful functor is faithful but not full: an arbitrary underlying set function need not be monotone. Reject a nonmonotone map as invalid, not a failed native lookup. An injective monotone map need not reflect order. Use the selected underlying finite set limit and induced order for equalizers/pullbacks. For colimits do not identify just the classes of the underlying set coequalizer: distinct such classes can become mutually reachable. The independent kernel finite-partial-orders-v0.cas exercises the relabeled subposet and equalizer, the non-reflecting bijection and the interval-collapse coequalizer with its actual factor and inverse comparison, the four-point pullback and nullary factors. The weak relation restricted from LinearOrders agrees as an entire typed operation family through its independently declared equality, not through agreement at a few points.

## Version 1

Extend comparisons to the named ordered scalar carriers N, Z, Q and the selected real-algebraic points, via the declared linear-order-to-partial-order action. Use exact comparisons of native values at those domains; coefficient/inclusion maps retain their actual order action where the declaration demands it.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
