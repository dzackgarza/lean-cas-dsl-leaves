# Groups implementation research

## Native computational implementation

[gap_groups.py](../../backends/gap_groups.py) uses `libgap.SymmetricGroup`, `CyclicGroup`, `AbelianGroup`, `GeneratorsOfGroup`, native homomorphisms, `Size`, `IsFinite`, `IsAbelian` and `Kernel`. These are the reuse basis for group construction, inverse/operations, quotient maps and finite-group computations. See [GAP reference manual](https://docs.gap-system.org/doc/ref/chap0.html). Inspect the actual selected source/target and retain native maps and their actual images. The existing adapter covers only specific admitted forms; its presence is not a complete group-category implementation.

Existing manifest: 12 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Use native libgap.MagmaByMultiplicationTable on the supplied nonempty finite labeled carrier, with a retained bijection from labels to the table positions; use actual native multiplication, and its associative/identity/inverse APIs only on the admitted domains. The shared image exercised the flip, left-zero and xor tables, including GAP IsAssociative and MultiplicativeNeutralElement. The additive spelling uses the selected additive structure, not an unrelated product. Reuse Sage/GAP native operations on the selected concrete scalar or vector parent and actual homomorphisms. Extend the same native calls along the admitted later parents; preserve operation and map identity. Use accepted formal laws, not backend classification as Lean evidence.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

### Version 1

Reuse GAP native group homomorphisms, presentations, subgroup operations, action homomorphisms and orbits with their actual maps. The finite target relations and actual actions are mathematical input data.

## Mathematical basis of the API

The selected group action is a hom G→Aut_Set(X), as in FOUNDATIONS §34. The orbit comparison [g]↦gx is well-defined on left cosets of Stab(x), injective since gx=hx iff h⁻¹g fixes x, and surjective by definition. Quotient group multiplication descends precisely for a normal subgroup, and a map constant on cosets is exactly a hom killing it. The free-group extension is evaluation of reduced words; relations descend via normal closure. For actual homomorphism algorithms consult [GAP reference ch. 40](https://docs.gap-system.org/doc/ref/chap40.html), and [ch. 41](https://docs.gap-system.org/doc/ref/chap41.html). Finite groups suffice for exhaustive searches; arbitrary finitely presented groups are not a decidable domain.
