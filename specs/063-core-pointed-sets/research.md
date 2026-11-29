# Core of pointed sets — implementation research

## Version 0

Use [Core(Sets)](../002-core-sets/research.md) for the selected actual bijection and inverse,
and [Pointed sets](../062-pointed-sets/research.md) for the marked triangle. Forgetting a
pointed isomorphism gives that very bijection, not another permutation of equal size.

**Native stabilizer computation.** Use the finite group-action implementation in
[Groups](../013-groups/research.md): GAP `SymmetricGroup` and `Stabilizer` on the selected
label bijection X≅Fin(n), retaining the stabilizer inclusion and its actual action on X.
The point is transported through the same selected bijection. For e:X≅Y with e(x)=y,
conjugation g↦e g e⁻¹ carries the stabilizer at x to that at y since
(e g e⁻¹)(y)=e g(x)=e(x)=y; conjugation by e⁻¹ is its inverse. Use the declared
composition and inverse and the group's actual homomorphism-by-images interface, with
both ambient and stabilizer maps. The comparative finite group-action research at
Groups covers GAP, Oscar and SymPy; reuse the actual existing GAP adapter, rather than
reimplementing permutation groups inside pointed sets. This is the stabilizer of the
selected action, not a cardinality-only computation or a new formal definition.
