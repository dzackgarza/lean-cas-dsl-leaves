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
