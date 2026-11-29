# Enumerated sets with monotone maps — implementation research

## Version 0

Use the selected native ranking and maps of [EnumeratedSets](../046-enumerated-sets/research.md); check monotonicity on the actual finite comparison, not the engine labels. The induced order is obtained by the ranking. No extra CAS for the wide subcategory. Sage rank/unrank is a selected enumeration only when it agrees with the declared mathematical comparison.

For an actual finite selected rank map r:X≅Fin(n), compare r_Y∘f∘r_X⁻¹ on the native finite chain using is_poset_morphism. Retain that same conjugated map and both ranking comparisons; do not sort X independently of its input ranking. This uses the [WellOrderedSets native binding](../065-well-ordered-sets/research.md) with the existing selected EnumeratedSets rank/unrank. No separate search of monotone maps is required.
