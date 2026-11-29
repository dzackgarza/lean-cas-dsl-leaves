# algebras — implementation research

The [category specification](spec.md) states the mathematical API. The decisions below use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** algebras_schemes.cas actual coefficient maps and placement for Q[x], C[x_i]; polynomial evaluation and RX07 coefficient transport. Requires CommutativeRings@1/2 and selected scalar map.

**Selected computation.** Use the existing native polynomial ring parent and its coefficient hom; the Under-category placement and induced map are formal. A map out of a polynomial algebra is the native R.hom(generator images,target,base_map=...) at the actual coefficients (use the specific parent signature), not an independent arithmetic engine. Reuse sage_presentations.py.

## Version 1

**Required use and dependencies.** #9 affine-variety and family source requirements: actual quotient algebra, maps, base change and differential relation maps; also original polynomial differential workload. Requires Ideals@1, Modules@1/2 and TotalModules@1 on the selected domains.

**Selected computation.** Use native Sage/Singular polynomial ideal/quotient construction and homs, actual tensor pushout via the two coefficient/presentation maps and relation ideal, and Jacobian matrix for the relation differentials with its actual module cokernel. Reuse Sage Extensions [algebra_modules.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/algebra_modules.py) and [schemes/base_change.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/schemes/base_change.py) where selected. For admitted exact polynomial presented module outputs use the existing Sage Extensions relation and Singular-backed module maps described in Modules@2. Purely formal free/quotient universal maps do not need a second backend. Full cotangent complex/relative derived tensor requires the selected actual resolution/model, not the Kähler module claimed to be the entire derived invariant.

## Choice of native realization

The algebra presentations and Kähler-differential quotients are actual ring/ideal and relation-module computations. Reuse the selected coefficient/polynomial and presented-module maps, rather than recreating these operations in another algebra backend. The concrete alternative implementations, input domains, native results and selection are compared in [047-ideals-r research](../047-ideals-r/research.md#comparative-selection-ideals-chosen-generators-and-relation-lifts); this category consumes that selected computation, with its actual mathematical maps. No additional engine is selected merely for this category distinction.
