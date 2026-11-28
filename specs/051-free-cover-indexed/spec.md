# Indexed free covers

Category: `cat.free_cover_indexed`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). See the [higher categorical notation](../README.md#mathematical-api-notation).

For selected R∈CommutativeRings and S∈Sets, FreeCover(R,S) is
the full subcategory on epimorphisms in the structured-arrow
category out of StandardFreeModule(R,S)=R^(S). This is the actual
LeanCategories.Modules.FreeCover definition, not a new record of
generators. It is the degree-zero epi augmentation of the
formal owner's truncated-resolution theory (FOUNDATIONS 13.10–13.11).
The family presently has discrete selected parameters; an index
bijection supplies a separate actual change-of-presentation
isomorphism, not an arbitrary reindexing operation of that family.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R∈CommutativeRings, S∈Sets and q:R^(S)↠M in Mod_R, the epi augmentation q is a point of FreeCover(R,S). An arrow to q':R^(S)↠N is f:M→N with f∘q=q'. Retain q and its actual codomain. | Modules/TruncatedResolutions.FreeCover, StandardFreeModule and the registered family fam.free_cover_indexed. Require the actual constructor and projections for admitted covers. |
| @0 | Forget:FreeCover(R,S)→Mod_R sends q↦M and an actual cover-preserving map to f. | fun.free_cover.forget, FreeCover.forget. |
| @0 | For a finite family a:S→U(M), extend along the free-module adjunction to R^(S)→M; its image factorization yields q:R^(S)↠I and i:I↪M. The point of FreeCover(R,S) is q, and the actual selected mono is retained through the subobject interface. | Finsupp.linearCombination, Finsupp.range_linearCombination, actual module image/quotient functors. |
| @0 | For a selected image or finitely generated module, select a finite S and a free-cover point in the corresponding fibre; recover the actual family by evaluating q on the canonical basis. For ideals compose with the selected ideal inclusion. A selected index bijection transports the free cover by the corresponding free-module isomorphism. | Existing free-cover construction and formal image factorization; expose the actual finite-cover choice family and comparison, not a generator-vector type. |

## Version 0

The initial computational domain is finite S, with selected integer,
rational and admitted finite coefficient-ring presentations. Use
the actual free extension and ordinary image/quotient data. The
finite-support module compares to the actual product module when S
is finite. Preserve the chosen index and cover through applications
and the ideal-generation roundtrip. A finite generating cover does
not assert that the target is free or that the cover is a derived
equivalence. The general indexed free module and resolution meaning
remain those of the formal owner's definitions.
