# Subobjects Groups implementation research

## Native computational implementation

[gap_groups.py](../../backends/gap_groups.py) already reads a retained subgroup inclusion or inventory, builds `libgap.Subgroup(G, supplied)` and calls `IsAbelian()`; it also calls native size/finiteness routines. Reuse the actual subgroup and its ambient inclusion. [group implementation research](../013-groups/research.md) describes native group/map operations. The formal source declares domain and inclusion functors and subobject operations. Verify the complete declared actions, retaining the actual monomorphism instead of recomputing a different subgroup.

Existing manifest: 11 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Reuse native GAP subgroups, kernel outputs, Size, IsFinite and IsAbelian through the existing group adapter.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

### Version 1

Reuse GAP subgroup lattice, normalizer, centralizer, conjugacy, normal closure, Sylow, composition series and coset operations with their native actual groups and maps.

## Mathematical basis of the API

Subgroup intersection and generated union are the meet and join by inclusion. Image/preimage adjunction follows from f(H)⊆K iff H⊆f⁻¹(K). If t conjugates H to K, then every transporter element has the form tn with n∈N_G(H), and conversely. Thus transporters are cosets with a chosen point, not groups unless the actual locus contains identity. Sylow existence and the Jordan–Hölder theorem are standard finite-group results; their algorithms and actual subgroup/quotient operations are documented in [GAP ch. 39](https://docs.gap-system.org/doc/ref/chap39.html), especially §§39.3–4,39.7–11,39.17–18. The action and orbit comparisons are those of Groups@0 and FOUNDATIONS §34.
