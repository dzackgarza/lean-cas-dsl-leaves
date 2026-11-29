# Indexed coordinatized modules — research

## Version 0

Reuse the selected Sage-family module, basis and exact matrix computations in [Modules](../025-modules-r/research.md) and [IndexedFreeCover](../051-free-cover-indexed/research.md). The category is a mathematical interface, not a separate required engine.

## Mathematical basis of the API

Composition with a pair of isomorphisms induces a bijection of mapping sets with inverse composition by their inverses, proving the coordinate formulas. Since the actual hom type of Coord is the hom type of the carrier, forget is full and faithful, without identifying objects with their coordinates.
