# Ideals of a fixed ring category interface

Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | principalIdeal(R,a:R) → Ideal(R); equal(R,I,J:Ideal(R)) → Prop, initially R=ℤ and selected principal ideals; identity/equality arrow in Disc(Ideal(R)) when admitted. | Modules/Operations idealsCategory; required PrincipalIdeal and admitted equality declarations based on actual Ideal.span and ideal equality. Retain the actual base R and ideal value. |
| @0 | annihilator(R,M) is the input ideal produced by the Core(Modules) functor, consumed by the same equality operation; it does not define a separate generator-valued API. | fun.modules.annihilator is Core(Modules)-owned; no ideal-membership/arithmetic port is implied merely by a scalar encoding. |

## Version 0

Modules/Operations: idealsCategory R = Disc(Ideal R), target of fun.modules.annihilator. Require the declared PrincipalIdeal(R,a) construction (Ideal.span {a} in the selected commutative ring) and equality/value representation over the selected ring. Initially implement integer principal ideals via their normalized nonnegative generators, with equality of actual ideals, and retain their R parameter. Begin with integer ideals and annihilators of restricted regular residue modules. Retain base ring and ideal, not just a scalar.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
