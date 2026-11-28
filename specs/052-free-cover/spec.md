# Finite-rank free covers

Category: `cat.free_cover`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). See the [higher categorical notation](../README.md#mathematical-api-notation).

The actual registered FreeCover(R,Fin(n)) category is the
finite-coordinate specialization of the indexed free-cover family.
Use the declared comparison at the formal owner and the same native
computations; the two registered families do not create two generator
algebras.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R∈CommutativeRings and n∈ℕ, FreeCover(R,Fin(n)) has objects q:R^(Fin(n))↠M and the actual cover-preserving linear morphisms f. Compare the free source with R^n via the finite-index finite-support equivalence. | Modules/CatalogueRegistration.freeCoverCategory, fam.free_cover, Modules/TruncatedResolutions.FreeCover. |
| @0 | Use the actual finite-index instance of the indexed free-cover construction and its forgetful action on the selected q and f, with the required comparison between the two family registrations. | See the [indexed free-cover API](../051-free-cover-indexed/spec.md); register the actual specialization/comparison at the mathematical owner rather than repeat the algorithm. |

## Version 0

Admit the finite n-indexed domains of indexed FreeCover@0, including
n=0. A selected coordinate vector gives a map on Fin(n); extension
and image retain the actual q and inclusion. Work jointly with the
ideal and module image interfaces. The same mathematical cover is
available through both admitted family presentations.
