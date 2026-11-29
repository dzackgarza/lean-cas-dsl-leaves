# Semigroups category implementation

Category: `cat.semigroups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a magma (X,m) with associative m, construct the corresponding object of Semigroups, the total of the associativity classifier. Its maps are actual multiplication-preserving arrows of the underlying magmas. | clf.magmas.associative total category; expose the actual associative finite-table constructor and map if absent. |
| @0 | The classifier forget functor Semigroups⥤Magmas retains the actual chosen multiplication m_S:U(S)×U(S)⟶U(S) and the underlying morphism. Use that morphism for multiplication. | clf.magmas.associative forget; use Magmas@0, not a second multiplication algorithm. |
| @0 | On admitted finite tables the property is ∀x,y,z, m(m(x,y),z)=m(x,m(y,z)). The decision is a decision of this proposition, not a new Semigroup object or formal proof. | Registered classifier; computed decision distinct from evidence. |
| @0 | For finite nonempty ordered family (x_i) in a selected semigroup, its product is the evaluation of any binary bracketing of the ordered family. For x and n≥1, positive powers are the constant-family instance. A word in the free semigroup S⁺ is a nonempty list of generators; retain its universal map to the target semigroup.  | Associative operadic action and free semigroup (nonempty words); actual selected positive-index object. |
| @0 | Generate the subsemigroup from a finite family in a finite semigroup by the magma closure; include membership, actual inclusion and chosen generating family. Compute principal left/right/two-sided ideals as S¹x, xS¹ and S¹xS¹ (S¹ is S with a unit adjoined if needed), and their inclusion relations. These are subsets of S, not ring ideals. | Semigroup closure, unit adjunction and selected subobjects; ordinary domain. |
| @0 | For finite S, idempotents {x:x²=x}, regular elements {x:∃y,xyx=x}, the left/right multiplication maps U(S)→U(S) at a selected x, and their images/fibres. Compute the actual monoid of translations by composition, respecting the side (right translations are contravariant). | Selected semigroup operation, classifier predicates and endomorphism monoid. |
| @0 | Semigroup hom set, products/equalizers, generated congruences and quotient/descent specialize the magma constructions with the inherited associative law. Compute on the actual finite table, without requiring a unit. | Magmas@0 and associativity classifier. |

## Version 0

Associativity induces the nonempty ordered finite-family fold with its actual coherent associative structure. For the ordinary realization all bracketings agree by associativity; empty input requires a unit refinement. This is not a change of the binary map domain.

Associative finite tables and the actual semigroup structure forgotten from the initial monoid parents. Formal Semigroups is the total of clf.magmas.associative, with its actual classifier forget and morphism action. The selected operation is the underlying magma map; retain associativity evidence. No independent replacement product is required for a computation realized by the declared underlying action.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
