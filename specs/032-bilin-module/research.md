# bilin module — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** Ordinary finite free field forms: actual pairings, adjoints, radicals, orthogonal sums and complements, quotient descent, restrictions, and the B0, RX08 and first RX-LIFT cases. Depends on actual Modules@0 and BilWForm@0.

**Selected computation.** Use native Sage exact module/linear map operations to restrict a pairing by the actual kernel/submodule inclusion i:K→M. In coordinates pull back each value component by iᵀB_j i; retain actual i and the value W. Use selected coordinate comparison to factor maps through the restriction. Reuse sage_bilinear_lift.py and Sage Extensions form_modules.py. A degenerate restriction is a valid formed object even when it cannot be admitted as a nondegenerate lattice.

For the ordinary finite-free field form, compute the actual curried adjoint from the native linear map on its tensor and selected Hom coordinates; radicals and orthogonal complement are the corresponding actual native kernels, including both handed choices. Orthogonal sum uses the selected direct sum and its component pairings. A form descends through a quotient precisely when the relation submodule lies in both radicals: replacing a representative changes the pairing only by terms with a relation argument. The existing native module, tensor and quotient interfaces supply these maps; no independent lattice algorithm is required. Later integral/isotropic-reduction domains retain their obligations at @2.

## Version 1

**Required use and dependencies.** RX-LIFT both full continuations, actual ChangeValue_α/baseChange_q, comparison forward/backward and nonzero factor. Requires Arrows(BilinModule)@1 and ordinary module maps.

**Selected computation.** Use actual native module maps and bilinear coefficient maps: postcompose each pairing by α and extend coefficients by q; compose selected restriction and comparison maps. The native solve/coordinate routines factor the supplied compatible map, never replace it by zero. Retain all four outputs of each lift (object, defining arrow, forward and backward) and compose those same maps. The required whole-map comparison is equality on actual finite-free generator families, not just observations at two sample points.

## Version 2

**Required use and dependencies.** #8 isotropic line in U, orthogonal complement, isotropic reduction e^⊥/Ze, swap, actual degenerate formed sublattices and scaling.

**Selected computation.** Reuse Sage Extensions form_modules.py and [lattice_morphisms.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/lattice_morphisms.py) isotropic_reduction, actual adjoint kernel and quotient operations. Scale the actual pairing, form orthogonal sum by block pairings; identity on carrier is not an isometry between scaled forms. The quotient by a relation descends only when the actual pairing vanishes on it in both arguments. Use native integral module/quotient maps from Modules@2; the nondegenerate lattice classifier is a separate question.

## Choice of native realization

The selected bilinear map is implemented by the actual native module maps and basis comparison on both arguments. The restriction, inclusion and descent reuse the native presentation interfaces; the lattice-specific operations remain at IntegralLattice. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
