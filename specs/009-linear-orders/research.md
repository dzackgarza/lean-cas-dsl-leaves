# linear orders — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** RX01 ordinary/reverse Fin(5) and carrier equality; requires Sets@1, PartialOrders@0.

**Selected computation.** Use the explicit selected chain Poset and its dual or actual comparison on integer positions, keeping the label bijection. Sage FinitePoset.is_lequal/is_less_than implements the relation. Reversal of a chosen order is not reversing engine sort order on values. Reuse the exact relation admission of [PartialOrders@0](../008-partial-orders/spec.md) and the native [Sage finite poset](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html) `is_chain`, `is_poset_morphism` and `dual`; check totality after the exact partial-order laws rather than accepting a linear extension. The empty relation on the empty set is total. For 2<0<1, the map to 0<1 given by f(2)=f(0)=0,f(1)=1 is monotone but not strictly monotone. Its dual has the same underlying map because reversing both inequalities preserves the monotonicity implication. The [actual Mathlib LinOrd source interface](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/Category/LinOrd.html) supplies OrderHom, dual and dualEquiv; the existing [formal carrier comparison](https://github.com/dzackgarza/lean-categories/blob/37be45cc96b97c378dcb317053217d216778bd34/LeanCategories/Catalogue/Semantics/Foundation/PowerSets.lean) has identity components and definitional naturality. The [archived actual operation restriction regression](https://github.com/dzackgarza/lean-cas-dsl/commit/9e414c20bf3e74d1512efcd3a7d026cbd834dd2e) requires equality of the whole weak-relation family before application; do not substitute native agreement of evaluated points.

Fullness and faithfulness into PartOrd follow because both hom sets are the monotone maps on the same selected relations. The ordinary Pos product cannot be inherited as a general LinOrd product: if a product of two two-point chains existed, the universal property on singleton maps would supply p,q with respective coordinates (0,1),(1,0). Either possible ordering of p,q would contradict monotonicity of one projection. Thus no alternative backend or lexicographic totalization can realize that product. Use the existing native poset operations on the actual finite domain; no independent linear-order evaluator or product wrapper.

## Version 1

**Required use and dependencies.** numbers.cas, factorization, spike exact-algebraic bounds and RX04.

**Selected computation.** Native ZZ, QQ, AA exact comparisons on their admitted domains, with actual scalar inclusions; see Sets@4 for certified interval bounds. Order properties/forget action are formal; no separate numeric engine.

## Choice of native realization

The finite linear order and its opposite are relations on the same selected carrier; use the actual native finite order and the exact scalar order at its selected parent. The concrete alternative implementations, input domains, native results and selection are compared in [008-partial-orders research](../008-partial-orders/research.md#comparative-selection-finite-relations-not-merely-sorted-labels); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
