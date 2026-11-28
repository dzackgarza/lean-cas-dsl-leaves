# Ideals of a fixed ring category interface

Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Version 0

Modules/Operations: idealsCategory R = Disc(Ideal R), target of fun.modules.annihilator. Require declared principal ideal construction and equality/value representation over the selected ring. Begin with integer ideals and annihilators of restricted regular residue modules. Retain base ring and ideal, not just a scalar.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
