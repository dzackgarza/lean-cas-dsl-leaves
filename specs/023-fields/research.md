# fields — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** fractions.cas, inverses.cas, prime residue field placements and arithmetic. Depends on CommutativeRings@0, Monoids/Groups unit domain.

**Selected computation.** Use Sage QQ and GF(p) or selected Zmod(p) field refinement, native nonzero test and inverse, actual field embeddings. The unit point includes inverse and underlying value; no division by zero or by arbitrary nonunit.

## Version 1

**Required use and dependencies.** RX07 actual F9 generator/constant forward/backward actions and both inverse compositions.

**Selected computation.** Select Sage finite field/quotient parent for the actual polynomial presentation; use explicit generator image hom to other parent and actual inverse, preserving coefficients. GAP GF(p^d) and Oscar finite fields offer field arithmetic, but replacing chosen quotient with engine canonical field requires additional explicit comparisons. Reuse sage_presentations.py.

## Version 2

**Required use and dependencies.** spike exact-algebraic and polynomial complex roots/factorization.

**Selected computation.** Use Sage AA/QQbar exact algebraic arithmetic and comparison, with selected coefficient maps. They realize the supported algebraic points of the full mathematical fields, not all real/complex numbers. Use the approximation relation of Sets@4 and preserve branch selection for sqrt. SymPy's symbolic radicals are useful for analytic forms but are not the chosen exact algebraic equality domain.
