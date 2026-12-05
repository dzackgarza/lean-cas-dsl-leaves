# Core of well-ordered sets — implementation research

## Version 0

Use [WellOrderedSets](../065-well-ordered-sets/research.md) and [Ordinals](../068-ordinals/research.md) for the actual selected order comparisons. In the stated domain the formal order-type computation is enough; no distinct native order-type solver. A general monotone map (e.g. a constant map) does not give an ordinal inequality.

For finite X use the two increasing comparison maps of [WellOrderedSets](../065-well-ordered-sets/research.md) and the native Ordinals()(n) value from [Ordinals](../068-ordinals/research.md), not a separately computed numerical order-type identifier. The unique order comparison to Fin(n) determines the result. For named ℕ use omega(0) and the declared comparison. The arrow of the core maps to equality of order types via the supplied order isomorphism.
