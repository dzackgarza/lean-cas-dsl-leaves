# Torsion-free modules — implementation research

## Version 0

Use the actual torsion_submodule and torsion_free_quotient_projection in the existing [Sage Extensions finite presentations](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations), which retain the selected quotient projection. The selected Smith comparison supplies the finite PID domain. Oscar and M2 have native presented-module arithmetic, but no new computation is needed at this property subcategory. Do not equate its objects with a chosen free summand.

In [finite presentation source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py) the methods torsion_submodule() and torsion_free_quotient_projection() return the represented subobject/projection. Use their actual endpoints. Apply a map out of M that kills the torsion by the quotient's native descent; every map to a torsion-free target kills it since r m=0 implies r f(m)=0. On finite PID presentations the target quotient is torsion-free, but a chosen splitting is additional data. No new quotient construction from invariant factors alone.
