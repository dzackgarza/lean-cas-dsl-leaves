# Abelian groups

Category family: `AbelianGroups`. Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). [Native implementation research](research.md). This is a required full property subcategory, not a claim of an existing catalogue identifier.

## Workload and dependency closure

The [native group-diagram workloads](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_group_products_and_coproducts_of_presentations.sage), [abelianization workloads](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_functors_out_of_groups.sage) and [free group workload](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/objects/test_free_group_of_rank_two.sage) require the abelianization target and its inclusion, actual abelian coproducts (distinct from group free products), and their universal maps. Co-develop with Groups@0 and the ordinary finite integral module presentations. Their underlying abelian structures are mathematical comparisons, not representations chosen from cardinality.

The independent [free-algebraic-constructions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/free-algebraic-constructions-v0.cas) exercises the corresponding free, product and quotient domain; the native-source demand and actual implementation comparisons are in [research.md](research.md).

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | AbelianGroups is the full subcategory of Groups on groups satisfying xy=yx. The inclusion preserves actual maps; the additive equivalent category is the category of ℤ-modules via integer multiples. Retain the actual multiplicative/additive and scalar-action equivalences. | Mathlib CommGrpCat, AddCommGrpCat and module-category comparison; expose their actual classifiers and functors. |
| @0 | For selected finite abelian groups and finite products of ℤ and finite cyclic groups, compute the finite biproduct (the direct product) with actual inclusions and projections, including the empty biproduct. For h_i:G_i→H, the coproduct mediator sends (g_i)_i to ∏ h_i(g_i); for k_i:K→G_i the product mediator is the tuple of k_i. Commutativity proves the fold is a homomorphism and the injections generate the product, proving uniqueness. | Actual finite biproduct and defining maps in AbelianGroups; the inclusion into Groups does not preserve coproducts in general. |
| @0 | Abelianization is the left adjoint described at Groups@0; the counit at an abelian group is the actual inverse of its quotient unit. The free abelian group on finite S is the additive free ℤ-module on S in multiplicative notation; retain generator unit, extension and relabeling. For free F(S), return Ab(F(S))≅ℤ^(S) and both maps by the adjunction. | Actual quotient, adjunction, free object and comparison, not a separately chosen isomorphic group. |

| @0 | For parallel maps f,g:A→B between selected finite abelian groups, return their coequalizer q:B→B/im(f−g) in additive notation, with the actual quotient and unique factor of every supplied coequalizing h:B→D into a selected finite abelian group. Equality of parallel homomorphisms is their mathematical equality (decidable by the images of a generating family in this domain), not native handle identity. Retain the original pair and q; determine the mediator by h=d∘q. | Actual finite coequalizer and its cocone and mediator in Ab, or their transported construction via the selected equivalence with ℤ-modules. |

## Version 0

Selected finite abelian groups, free groups' abelianizations and direct sums of named finite cyclic groups and finitely generated free abelian groups. Include the actual C₂⊕C₂, ℤ⊕C₂ and unit/counit/mediator maps required by the native sources. Include the [historical finite coequalizer demand](https://github.com/dzackgarza/sage-categories/blob/93c8ff4/tests/algebra/test_abelian_coequalizer_scaffold.sage) for zero and doubling from C₂ to C₄, with actual projection and mediator, equal projected maps and distinct original maps. No arbitrary isomorphism search for infinite groups.
