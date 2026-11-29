# Core of pointed sets — implementation research

## Version 0

Use the selected finite-set maps and extents from [Sets](../001-sets/research.md#foundational-finite-construction-calculus). The native Sage FiniteSetMaps maps are the actual objects of the ordinary finite-map realization; evaluate and compose them without rebuilding a map algebra. For a general finite diagram the selected Catlab limit/colimit computation returns the actual cone and mediator through the specified labels. CAP FunctorCategories supplies a real alternative finite-diagram representation, compared in the linked research. A symbolic set expression or exact scalar kernel does not supply the actual slice triangle. No separate backend implementation is required for the formal category constructor itself. For the stabilizer of a finite labeled set, use GAP SymmetricGroup, Stabilizer and the selected actual bijection to its natural action, as in [Groups](../013-groups/research.md).
