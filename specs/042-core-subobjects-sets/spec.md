# Core of subobjects of sets category interface

Category: `cat.core_subobjects_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For S,T∈Ob(Subobjects(Sets)), e:S≅T determines the arrow in Core(Subobjects(Sets)), retaining its two squares. The ambient and domain components induce the actual isomorphisms ambient(S)≅ambient(T), domain(S)≅domain(T) in Sets. | Actual Core of the mono-arrow category; Foundation/Subsets ambientEquiv and selected projections. |
| @0 | PointPredicatesFunctor:Core(Subobjects(Sets))⥤Sets, S↦Ω^ambient(S), e↦p↦p∘ambientEquiv(e)⁻¹; SubsetPredicatesFunctor sends S↦Ω^𝒫(ambient(S)), e↦P↦(A↦P(ambientEquiv(e)⁻¹[A])). These are the actual predicate-set functors. | fun.subsets.point_predicates, fun.subsets.subset_predicates; use actual ambient equivalence and inverse transport. |
| @0 | Contains:Core(Subobjects(Sets))⥤Elements(PointPredicatesFunctor), S↦(S,p_S:ambient(S)⟶Ω) with p_S(x)=(x∈range i_S). SetEq:Core(Subobjects(Sets))⥤Elements(SubsetPredicatesFunctor), S↦(S,P_S:𝒫(ambient(S))⟶Ω) with P_S(A)=(A=range i_S). Map actions are the actual lifted core isomorphism arrows preserving these predicates. | fun.subsets.contains, fun.subsets.set_eq. These are predicate-valued functor actions, not Boolean operations on a subobject with no argument. |
| @0 | For S=(i:E↪X), T=(j:F↪Y), the actual isomorphism object consists of pairs (e:E≅F,a:X≅Y) with a∘i=j∘e. At fixed ambient and fixed a=id_X, its nonemptiness is exactly equality of extents; when a is selected, compute its unique domain comparison iff a[im i]=im j. For finite arbitrary ambient sets select a whole pair when extents and complements have matching finite cardinals.  | Actual core of mono-arrow category, isomorphism fibre and induced domain/ambient maps. |
| @0 | Transport a selected subset point, its complement and inclusion under a:X≅Y, with inverse direct image under a⁻¹, and the corresponding predicates. Cardinality of the domain is the core-domain action followed by Sets cardinality, not the cardinal of the ambient.  | Actual core-domain/ambient and power-object comparisons. |
| @1 | Extend the same functors and comparisons to selected named/symbolic subobjects, with actual ambient and inclusion maps. | Same declared domains/transport; native decisions evaluated at actual points or subset arguments in target categories. |
| @1 | For named and symbolic ambient isos, extend transport of selected subsets, predicate elements and fixed-ambient equality to the supported actual map/domain representations. Do not infer arbitrary ambient isomorphisms by symbolic cardinal invariants. | Core(Sets) and Subobjects(Sets)@2 actual supported comparisons. |

## Version 0

Foundation/Subsets; actual Core(Subobjects(Sets)), selected ambient, inclusion and forward/inverse isomorphisms. Required with the finite restriction of Subobjects(Sets)@0, not after completed Sets. Membership and equality functors land in the declared point/subset predicate element categories.

## Version 1

Actual selected isomorphisms of named and admitted symbolic subobjects with the same ambient/map data as Subobjects(Sets)@1/2. Preserve inverse and inclusion compatibility; the actual contains/set_eq functor actions use their declared point/subset predicate targets.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
