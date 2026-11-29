# bil wform — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** B0 formed hyperbolic pairings and RX08 actual carrier/value objects and maps. Requires Modules@0 and Sets@3 bilinear maps.

**Selected computation.** Use the existing native Sage form and matrix pairing computation (sage_bilinear_lift.py); pairing with values W is the actual linear map from the tensor, represented by component matrices only in a selected basis. Formed map (f,α) retains both components and compares αb with b'(f⊗f) on the generating pairs. Native matrix operations and tensor comparison from Modules, not a second form algebra. Reuse Sage Extensions [form_modules.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/formed/form_modules.py) for actual variable/fixed value transformations on the admitted domain.

## Version 1

**Required use and dependencies.** lattices.cas metric dual/discriminant and their actual defining maps/cokernel, RX-LIFT value/scalar map actions. Requires Modules/Quotients@1 and BilinModule@1.

**Selected computation.** For integral nondegenerate form use native Gram matrix, rational inverse/dual, Sage IntegralLattice.dual_lattice() and discriminant_group(), and actual Smith quotient projection; existing sage_discriminant.py computes only order/descriptor and must be bound to the actual native quotient and maps rather than reconstructed from order. Use native module quotient for the actual formed cokernel, with its relation submodule in value module containing the image and cross terms demanded by descent; compare to the accepted formed cokernel at the declared domain. Sage Extensions form_modules.py and [discriminant_modules.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/framed/formed/discriminant_modules.py) are the reuse source for maps beyond the built-in scalar-valued lattice model. Do not use Oscar merely to calculate determinant when Sage already provides the actual module and form.

## Choice of native realization

The formed pairing and its radical/dual/quotient operations use the selected module tensor and map implementation. For integral lattice-specific algorithms see the IntegralLattice comparison; neither matrix determinants nor abstract isometry classes implement these actual form maps. The concrete alternative implementations, input domains, native results and selection are compared in [025-modules-r research](../025-modules-r/research.md#comparative-selection-actual-maps-and-presentations); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
