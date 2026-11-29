# Division rings — implementation research

## Version 0

Use Sage native exact rational and prime-residue parents. The documented [Quaternion algebra](https://doc.sagemath.org/html/en/reference/quat_algebras/sage/algebras/quatalg/quaternion_algebra.html) supplies native multiplication, conjugate and norm; for the rational Hamilton algebra the norm is a sum of four rational squares, nonzero on every nonzero element, so inverse is conjugate divided by norm. Use those native operations with actual ordered products. Oscar/Hecke quaternion algebras and Magma have genuine native alternatives; the selected Sage parent already composes with the existing exact arithmetic and module interface. Scalar matrix rings provide the noncommutative action control but are not division rings. Do not require classification of arbitrary division algebras.
