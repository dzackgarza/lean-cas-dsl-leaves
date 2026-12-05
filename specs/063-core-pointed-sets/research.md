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

The formal owner already supplies [stabilizerAmbient](https://github.com/dzackgarza/lean-categories/blob/583c73c73f2e9b585c50d2b65944aa9a031133cc/LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean#L406-L426), comparing the ambient codomain to Aut of the underlying pointed object. Use both actual components of this natural isomorphism through the chosen native label comparison, not equality of independently constructed group handles. This requires the finite Aut action at Core(Sets)@1, not the later End construction. GAP's right-action multiplication convention requires e^-1*g*e for the permutation representing the mathematical left-composition conjugation e∘g∘e⁻¹. A native probe with SymmetricGroup(4), Stabilizer at 1 and 2, e=(1,2,3) and GroupHomomorphismByImages on the ambient and restricted generators returned orders 6, 6, image (1,3) of (2,3), and a bijective restricted map. [GAP ConjugatorIsomorphism](https://docs.gap-system.org/doc/ref/chap40.html) is another native option: the same probe returned the correct image and a range equal to K but not identical to the selected native K. Prefer GroupHomomorphismByImages on the selected source and target groups here, or retain the actual comparison from the conjugated range to K; no new group algorithm is needed. Compare actual evaluations after transport, including the reverse-order permutation which moves the new mark; reuse the ordinary finite group and subgroup map interfaces. The independent kernel fixture pointed-stabilizers-v0.cas exercises the square, its inverse, and the ambient natural comparison.

The existing `backends/gap_groups.py` group/encoder branches for `obj.sets.permutations` lower a numeric degree to SymmetricGroup and encode ListPerm on 0-based indices. That is not an implementation of Aut(X) on arbitrary labeled X, nor does it retain a selected subgroup's point representation. Replace that degree-only route for this interface with the retained native group and the actual inverse label comparison; keep the legitimate Fin(n) specialization through the same comparison. GAP SymmetricGroup(0) returns a group of order 1, so the empty finite Aut domain needs no alternate engine.
