# Slices of Sets — implementation research

## Version 0

**Required native computations.** Evaluate, compare and compose the actual finite maps
in a triangle over B. For h:A→B and p:X→B, use the selected pullback of h and p from
[Sets finite maps, diagrams and quotient descent](../001-sets/research.md#foundational-finite-construction-calculus); retain both projections. Postcomposition uses the existing map composition.
For the adjunction take r:X→A and q:Y→B. The transpose of u:X→Y with q u=h r
is the actual mediator X→A×_B Y with components r,u. Its inverse composes with
the projection to Y. Thus the two maps are inverse by
pullback uniqueness; there is no additional numerical adjunction algorithm.

For finite slice limits, the diagram includes B and every structure arrow; the
ordinary limit cone consequently gives its arrow to B. For colimits use the ordinary
colimit and the mediator induced by the given arrows to B. The empty diagram gives
id_B and ∅→B, respectively. A fibre is the pullback along the selected point.

**Implementation decision.** Reuse the selected Sage finite maps, product/pullback
constructions and Sage Extensions selected finite-diagram cones and mediators; their actual conversions
and comparative CAP alternative are documented in Sets. A separate slice engine
would duplicate exactly these computations. Merely calculating a fibre cardinality
or the size of a pullback does not supply the required triangle. The generic formal
slice constructor, adjunction and comparisons belong to lean-categories.

For a map u:(X,p)→(Y,q) over B, its pullback action is the
mediator with first component the projection to A and second component
u after the projection to X. The commuting triangle gives compatibility;
uniqueness implies identity and composition, and the counit is the second
projection. Use the actual [pullback_construction](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/abstract_categories/cat.py#L893-L905).
The [research several-slices correction](https://github.com/dzackgarza/research/commit/c61988a1f45aece8cc41daca6e1657db32aa2d1f)
recorded loss of a second arrow on the same carrier. The current contract
retains each selected arrow explicitly, including when the base is the
same; do not reproduce the historical carrier/category-keyed cache.
