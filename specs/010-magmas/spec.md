# Magmas category implementation

Category: `cat.magmas`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets), m:X×X⟶X, (X,m)∈Ob(Magmas) in the actual total of the binary-operation classifier. For (Y,n), f:X⟶Y satisfying f∘m=n∘(f×f) determines (X,m)⟶_Magmas(Y,n). | clf.sets.binary_operation total category and actual map law; required selected finite-table constructor exposure. |
| @0 | For M∈Ob(Magmas), its selected binary operation m_M:U(M)×U(M)⟶U(M). The classifier forget functor Magmas⥤Sets acts on M and its actual multiplication-preserving arrows. | Required general magma operation and agreement with selected monoid multiplication; clf.sets.binary_operation classifier-forget object/map action. No associativity or unit required. |
| @0 | For a selected binary operation on X, evaluate the operation associated to an actual finite planar rooted binary tree on its ordered leaves: each internal node uses the chosen operation. Distinct trees are distinct operations unless the selected equations identify them. The free magma on a set S has nonempty binary trees with leaves in S, its insertion of generators and evaluation in any target magma along S→U(M). | FOUNDATIONS §§8–12 and Addendum Free Operadic Algebras; actual free/forget adjunction, initially explicit finite trees, not an enumeration of the free magma. |
| @0 | For finite magma M, a family a:S→U(M) generates the intersection of all operation-closed subsets containing its image; return the actual submagma inclusion, including empty closure if admitted by the category. For a finite table a subset is a submagma iff closed under every ordered pair. Evaluate the generated closure and induced restriction maps.  | Property/structure classifiers on subobjects and actual image factorization of the free extension. |
| @0 | The mapping set Hom_Mag(M,N) is the subobject of U(N)^U(M) defined by f(m(x,y))=n(f(x),f(y)) for all x,y. Decide membership, enumerate finite homs when demanded, evaluate and compose the actual homomorphisms. Compute finite product and equalizer with inherited operation, projections/inclusion and their mediators.  | Selected operation-preserving square and ordinary created limits. |
| @0 | A congruence E on U(M) is an equivalence relation compatible with the selected operation in both inputs. For finite tables compute the least congruence containing a specified relation and form its quotient magma with the quotient hom and descent of every E-constant hom. For a hom f the relation f(x)=f(y) yields its coimage and actual comparison with the image.  | Actual quotient universal property; operation descent through the compatible relation. |

## Version 0

The fixed binary operation m has exactly two arguments. A longer composite requires an actual specified tree of operations or the admitted associative refinement.

Actual finite nonempty labeled carriers with a supplied closed binary table, plus the selected multiplicative operation of the initial integer/rational/residue/monoid parents. Formal Magmas is the total of clf.sets.binary_operation (Algebra/Catalogue/Magmas). Preserve the chosen operation and actual carrier/operation-preserving maps. Expose the binary map M x M -> M on the selected operation; if a general magma evaluation row is absent, register it at this mathematical owner with agreement with existing op.monoids.mul on the selected forgetful action. No associativity or unit is presumed. Evaluate native supplied table or actual parent operation; no new multiplication semantics in the kernel.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
