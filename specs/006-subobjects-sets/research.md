# subobjects sets — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0/v1 membership, equality, union/intersection: actual subset extent and inclusion. Requires Sets@0 for initial predicates; co-develop Sets@1, Arrows(Sets)@0 and the Slice(Sets)@0 mono slice interface for finite images, pullbacks, mono factors and their adjunction.

**Selected computation.** Reuse Sage Set on decoded values, native intersection/union and the inclusion map from actual extent to ambient; equality/containment compare images in that ambient. No duplicate CAS hierarchy for mono arrows. Reuse [Sage FiniteSetMaps](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_set_maps.html) for graph application with its actual endpoints, the selected image factorization and native pullback construction in [Sets research](../001-sets/research.md#foundational-finite-construction-calculus). The existing Sage adapter's graph/product pullback is not by itself a complete factorizer. Native Sage sets or Python sets alone cannot preserve relabeled inclusion maps; SymPy symbolic sets add no capability on these finite graphs. Reuse the selected native map and construction routines, not a separate adjunction algorithm.

For i:S↪X and j:T↪Y, a square f i=j a exists exactly when f[im i]⊆im j. This is equivalent to im i⊆f⁻¹[im j], by pointwise membership. The chosen pullback factor of (i,a) and the unique mono factor of the image inclusion through j give the two transposes; composing with the defining projections recovers a. Each factor is unique by monicity, hence the transpose bijection is natural, and the triangle composites are identities in the thin fibres. Equal ranges do not imply equality of chosen monos. The native finite graph and set API suffice. Reuse Mathlib [MonoOver](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Subobject/MonoOver.html) (exists, pullback, existsPullbackAdj) and [Subobject](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Subobject/Basic.html) (thin-skeleton quotient) at the formal owner; expose the actual fibre functors and adjunction, not a boolean test of an existential alone. Mathlib’s map requires a mono base arrow; use exists for general f.

## Version 1

**Required use and dependencies.** RX02 direct image under reversal and named ambient extensions; requires Sets@2. The finite adjunction is already @0.

**Selected computation.** Use native finite maps, Set membership, direct image by application and inverse-image filtering on the actual finite domains; retain the square and restriction map.

## Version 2

**Required use and dependencies.** functions/ellipses/differentials and spike roots/primitive cosets plus #7 infinite-image equality.

**Selected computation.** Use selected SymPy symbolic domains in Sets@4 and Sage exact polynomial/module subobjects; the equality of rational spans is not equality of integral images. Actual source predicate and inclusion are retained. The exact affine integer image/preimage and containment calculation is the existing integer congruence specialization in [Sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); use those same native integer calls rather than relying on undecided ImageSet inclusion or separate symbolic predicate implementations. No general symbolic subset decision beyond the specified domains.

## Choice of native realization

The actual subobject retains its inclusion in the same ambient. Concrete finite images use the chosen native maps/sets; symbolic subset operations use the selected predicate domain, not a second ambient representation. The concrete alternative implementations, input domains, native results and selection are compared in [001-sets research](../001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
