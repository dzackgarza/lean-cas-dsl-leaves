# Subobjects Groups implementation research

## Native computational implementation

[gap_groups.py](../../backends/gap_groups.py) already reads a retained subgroup inclusion or inventory, builds `libgap.Subgroup(G, supplied)` and calls `IsAbelian()`; it also calls native size/finiteness routines. Reuse the actual subgroup and its ambient inclusion. [group implementation research](../013-groups/research.md) describes native group/map operations. The formal source declares domain and inclusion functors and subobject operations. Verify the complete declared actions, retaining the actual monomorphism instead of recomputing a different subgroup.

Existing manifest: 11 registrations whose input forms are associated with this category in the published contract's catalogue snapshot. Reuse relevant calls in [`backends/gap_groups.py`](../../backends/gap_groups.py); the actual accepted declarations, not this snapshot, determine the complete category interface.

## Version-specific implementation choices

### Version 0

Reuse native GAP subgroups, kernel outputs, Size, IsFinite and IsAbelian through the existing group adapter.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.
