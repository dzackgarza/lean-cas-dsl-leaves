# Ideals of a fixed ring category interface

Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Version 0

Modules/Operations: idealsCategory R = Disc(Ideal R), target of fun.modules.annihilator. Require the declared PrincipalIdeal(R,a) construction (Ideal.span {a} in the selected commutative ring) and equality/value representation over the selected ring. Initially implement integer principal ideals via their normalized nonnegative generators, with equality of actual ideals, and retain their R parameter. Begin with integer ideals and annihilators of restricted regular residue modules. Retain base ring and ideal, not just a scalar.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
