# Subset predicates of subobjects category interface

Category: `cat.subsets.subset_predicates`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For actual Elements(SubsetPredicatesFunctor) object (S,P), P:𝒫(ambient(S))⟶Ω and A:1⟶𝒫(ambient(S)), evaluate P∘A:1⟶Ω. On selected set_eq, this is A=range(i_S) in the actual ambient. | Actual Elements(ambientSubsetPredicates) object and typed predicate application, with fun.subsets.set_eq. Required evaluation/port exposure where needed. |
| @0 | For e:S≅T, transported P':𝒫(ambient(T))⟶Ω is A↦P(ambientEquiv(e)⁻¹[A]); the actual element-category arrow (S,P)⟶(T,P') projects to e. Projection:Elements(SubsetPredicatesFunctor)⥤Core(Subobjects(Sets)). | Actual elements construction and underlying ambientSubsetPredicates action at Core(Subobjects). |
| @0 | For a selected equality predicate P:𝒫(X)→Ω, evaluate at an actual subset point A and recover its truth extent in 𝒫(X); for P(A)=(A=im i) this extent is the singleton of im i. Include membership in that fibre, and its actual singleton comparison when needed. For other admitted finite predicate points P compute their actual truth subsets in 𝒫(X).  | Actual predicate element and classified extent, not equality of encodings. |
| @0 | At a common ambient X, subset inclusion A⊆B is the point of Ω determined by ∀x,x∈A⇒x∈B; equality is both inclusions. For an ambient iso a:X≅Y the actual map on subset arguments is direct image, and transport P′ is precomposition with its inverse. Compose the selected transports and compare equality predicates on their actual domain.  | Power-object core action and actual predicate naturality. |
| @1 | Extend predicate evaluation and transport to the selected named/image/progression/primitive-coset domains, using the same actual ambient and maps. | Same selected predicate; no arbitrary symbolic extensionality claim. |
| @1 | Extend evaluation and the fixed-ambient inclusion/equality decisions to the named symbolic subobjects (e.g. normalized arithmetic progressions and polynomial root supports). A proof or decision of arbitrary extensional equality is not available merely from a common finite description; only the admitted exact predicate domains are computed.  | Subobjects(Sets)@2 and actual symbolic-domain comparisons. |

## Version 0

Foundation/Subsets; elements category of the subset-predicate functor and fun.subsets.set_eq from Core(Subobjects(Sets)). Begin with finite selected subobjects and ambient; retain the comparison predicate and input.

## Version 1

The selected extensional equality predicates on named and admitted symbolic subobjects of Subobjects(Sets)@1/2. Use actual ambient inclusions and the declared finite/image/progression/primitive-coset decision domains; do not compare symbolic print forms as mathematics.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
