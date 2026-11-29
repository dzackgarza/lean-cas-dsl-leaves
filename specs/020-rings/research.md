# rings — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** numbers.cas, session/ring-arithmetic.cas and RX05: scalar rings, exact arithmetic, both inherited carrier routes.

**Selected computation.** Sage ZZ, QQ, Zmod(n), +, *, unary -, power, numerator/denominator through the actual rational representation. Preserve the chosen ring and ring map; do not rely on native coercion to decide ambiguous formal routes. Sage native calls already used in sage_symbolic.py. FLINT/PARI are mature arithmetic engines exposed through Sage; direct python-flint fmpz/fmpq would add parent/map glue here.

## Version 1

**Required use and dependencies.** polynomials.cas, linear_algebra.cas, inverses.cas and spike M/P cases; depends on CommutativeRings@1, Modules@0, Coord and actual unit groups.

**Selected computation.** Sage PolynomialRing and matrix/MatrixSpace(R,n), native coefficient maps/hom, determinant/trace/charpoly/rank/inverse calls with actual source/target. For square matrices the unit test must use the actual ring; nonzero determinant is sufficient over a field, not over an arbitrary ring. Do not use inverse over QQ to answer membership in Mat_n(ZZ)^×. Symplex [matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html) has exact rational/integer and symbolic matrices, including normal forms; Sagebrush and Symox are candidates for exact kernels, but none of the read evidence supplies the full dependent module/quotient interface. Retain Sage native parent/map support instead of building that interface from scratch.

## Version 2

**Required use and dependencies.** spike exact algebraic and polynomial roots, several_variables.cas and composed.cas.

**Selected computation.** Use Sage AA/QQbar and PolynomialRing over actual algebraic coefficient domains; named real/complex field objects are not just AA/QQbar as mathematical objects. Use selected maps when changing coefficient parents and native multivariate degree/derivative. See Sets@4 for precise algebraic domain and SymPy symbolic roles.

## Version 3

**Required use and dependencies.** series.cas/RX09/spike series truncation and coefficients.

**Selected computation.** Use LazyPowerSeriesRing and coefficient(n), truncate(n), native +, * and powers, with actual R[[t]]/(t^n) class and coefficient map. Use declared finite observation, not a total equality on arbitrary infinite coefficient functions. [Sage lazy series](https://doc.sagemath.org/html/en/reference/power_series/sage/rings/lazy_series.html).
