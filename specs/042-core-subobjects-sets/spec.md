# Core of subobjects of sets category interface

Category: `cat.core_subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | coreIso(S,T,e) → Hom_Core(Subobjects)(S,T) with actual inverse square; ambientEquiv(e):ambient(S)≅ambient(T) and domainEquiv(e):domain(S)≅domain(T). | Actual Core of the mono-arrow category; Foundation/Subsets ambientEquiv and selected projections. |
| @0 | pointPredicates(S) → (ambient(S)→Prop) in Sets; pointPredicates(e)(p) → p∘ambientEquiv(e)⁻¹; subsetPredicates(S) → (Set(ambient(S))→Prop); subsetPredicates(e)(p)(A) → p(preimage of A under ambientEquiv(e)). | fun.subsets.point_predicates, fun.subsets.subset_predicates; use actual ambient equivalence and inverse transport. |
| @0 | contains(S) → (S,p) in PointPredicates, p(x) means x∈range(i); contains(e) → actual element-category map. set_eq(S) → (S,P) in SubsetPredicates, P(A) means A=range(i); set_eq(e) → induced element-category map. | fun.subsets.contains, fun.subsets.set_eq. These are predicate-valued functor actions, not Boolean operations on a subobject with no argument. |
| @1 | Extend all these functor actions and selected core comparisons to named and admitted symbolic subobjects of Subobjects(Sets)@1/2. | Same declared domains/transport; native decisions evaluated at actual points or subset arguments in target categories. |

## Version 0

Foundation/Subsets; actual Core(Subobjects(Sets)), selected ambient, inclusion and forward/inverse isomorphisms. Required with the finite restriction of Subobjects(Sets)@0, not after completed Sets. Membership and equality functors land in the declared point/subset predicate element categories.

## Version 1

Actual selected isomorphisms of named and admitted symbolic subobjects with the same ambient/map data as Subobjects(Sets)@1/2. Preserve inverse and inclusion compatibility; the actual contains/set_eq functor actions use their declared point/subset predicate targets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
