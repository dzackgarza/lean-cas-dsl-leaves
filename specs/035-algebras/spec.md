# Algebras category implementation

Category: `cat.algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | scalarAlgebra(R,A,φ:R→A) → Algebra_R with actual structure map; polynomialAlgebra(R) → Algebra_R on R[x]; mvPolynomialAlgebra(R,n) → Algebra_R on R[x₀,…,xₙ₋₁]. | obj.algebras.scalar_extension, obj.algebras.polynomials, obj.algebras.mv_polynomials; use the actual scalar-extension declaration and its parameters. |
| @0 | realOverIntegers(),realOverRationals(),complexOverIntegers(),complexOverRationals(),complexOverReals() → respective selected algebra object. | obj.algebras.real_integer, obj.algebras.real_rational, obj.algebras.complex_integer, obj.algebras.complex_rational, obj.algebras.complex_real. |
| @0 | algebraMap(A,B,f;compatible with structure maps) → Hom_Alg_R(A,B); forget(A),forget(f) → CommutativeRings; structureMap(A):R→forget(A) when selected. | Actual algebra hom and coefficient map; fun.algebras.forget. Formal construction and forgetful interpretation may suffice without a computed leaf port. |

## Version 0

The actual selected commutative base ring and structure map R -> A, initially the polynomial and multivariate polynomial algebras over Q and C required by the source, and the registered scalar-extension examples. Use obj.algebras.polynomials/mv_polynomials/scalar_extension and fun.algebras.forget in Algebra/Algebras, and the named coefficient-map algebras in NamedCommutativeRings. Formal placements are settled by their actual structure and need no invented computational call. When a computation demands the actual constants or coefficient maps, preserve the selected morphism and ring parent.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
