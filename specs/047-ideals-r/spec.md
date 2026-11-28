# Ideals of a fixed ring category interface

Category: `cat.ideals_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For commutative R, Ideals(R)=Disc(Ideal R). For a:1⟶U(R), principalIdeal_R(a)=⟨Ideal.span{a(*)}⟩∈Ob(Ideals(R)). Equality compares the actual ideals, initially for R=ℤ and selected principal ideals; the equality arrow is an arrow of Disc(Ideal R). The ideal is not a point of R. | Modules/Operations idealsCategory; required PrincipalIdeal and admitted equality declarations based on actual Ideal.span and ideal equality. Retain the actual base R and ideal value. |
| @0 | The input to this equality can be Ann_R(M)∈Ob(Ideals(R)) produced by the declared Core(Mod_R) functor. For R=ℤ an ideal may be encoded by its unique nonnegative generator, but that encoding denotes the ideal object, not an integer point. | fun.modules.annihilator is Core(Modules)-owned; no ideal-membership/arithmetic port is implied merely by a scalar encoding. |

## Version 0

Modules/Operations: idealsCategory R = Disc(Ideal R), target of fun.modules.annihilator. Require the declared PrincipalIdeal(R,a) construction (Ideal.span {a} in the selected commutative ring) and equality/value representation over the selected ring. Initially implement integer principal ideals via their normalized nonnegative generators, with equality of actual ideals, and retain their R parameter. Begin with integer ideals and annihilators of restricted regular residue modules. Retain base ring and ideal, not just a scalar.

Use the actual admitted declarations and complete selected outputs. A distinct computational implementation is needed only for demanded computational ports; formal constructors and proof discharge do not require synthetic calls. Co-develop the necessary interfaces with actual object and map outputs consumable through the common kernel.
