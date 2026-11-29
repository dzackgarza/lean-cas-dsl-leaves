# Point predicates of subobjects category interface

Category: `cat.subsets.point_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For an actual Elements(PointPredicatesFunctor) object (S,p), with p:ambient(S)⟶Ω, and x:1⟶ambient(S), evaluate p∘x:1⟶Ω. On the selected membership predicate this is x∈range i_S. | Actual Elements(ambientPredicates) object and typed function application, with declared membership predicate fun.subsets.contains. Required evaluation/port exposure where needed. |
| @0 | For e:S≅T and p:ambient(S)⟶Ω, its transport is p'=p∘ambientEquiv(e)⁻¹:ambient(T)⟶Ω. The element-category arrow (S,p)⟶(T,p') projects to the actual core arrow e. Projection:Elements(PointPredicatesFunctor)⥤Core(Subobjects(Sets)). | Actual elements construction and underlying ambientPredicates action at Core(Subobjects); do not compute an unrelated predicate. |
| @0 | For selected predicate p:X→Ω in a point-predicate element, its truth extent is E={x:p(x)}↪X, with the actual equivalence to the selected subobject when p=contains(S). For finite X evaluate its fibre at every actual point, compute its finite truth subset, and restrict p along any selected map Z→X by composition.  | Predicate classification and pullback of the actual map, not a new truth-value encoding. |
| @0 | For p,q on the same actual ambient, conjunction/disjunction/negation are pointwise meet/join/complement in Ω^X; compute the classified truth subobjects and actual comparison to their intersection/union/complement. This operation returns a new predicate with its selected ambient; it does not assert that the original predicate element was the same subobject.  | Actual predicate-set object and power classification. |
| @1 | Extend predicate evaluation and transport to the admitted named, bounded, progression/image, root-support and included-domain points of the actual ambient sets. | Same predicate map, with supported exact decision domain; an undecided proposition is not false. |
| @1 | For the admitted bounded arithmetic, polynomial-root, progression and inclusion predicates of Sets@4, decide p(x) at actual points and compute restricted/image predicates via the selected subobject maps. Quantified finite decisions reduce to the actual finite fold, not testing finitely many points of an infinite domain.  | Actual decidable domain and Subobjects(Sets)@2; finite quantification. |

## Version 0

Foundation/Subsets; elements category of the point-predicate functor and fun.subsets.contains from Core(Subobjects(Sets)). On finite selected extents retain ambient, subobject, predicate and input point; decide through the declared interface.

## Version 1

Membership of the explicit named and admitted symbolic subobjects of Subobjects(Sets)@1/2, at their actual ambient points. Retain the predicate and selected inputs; use declared native decisions for finite, progression, bounded, root-support and included number-domain cases. Unknown is a distinct outcome, not false.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
