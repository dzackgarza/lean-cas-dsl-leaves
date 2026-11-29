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

## Comparative selection: field presentations and exact algebraic points

The RX07 maps are prescribed maps between *two particular* finite-field presentations. Their inverse compositions and coefficient actions are later observed. For @2 the actual algebraic real/complex points, chosen embedding, exact equality, and rational error bounds must be retained; decimal proximity and a minimal polynomial alone cannot distinguish conjugate roots.

* Sage GF with specified modulus and explicit hom by generator image, and the existing quotient-parent/map implementation in sage_presentations.py, realize RX07 without selecting a different canonical field. GAP GF and Oscar/Nemo finite fields have native exact arithmetic and maps; a canonical field presentation can be used only with the actual comparisons to both source presentations. Sagebrush's [FiniteFieldHomomorphism and Homset](https://github.com/sagemathinc/sagebrush/blob/2de564fb314dc3eb2c63d9b87864f3a3803ed4a7/lib/_sage_ff.py#L3187-L3315) supply real map objects, not just modular scalars. SymPy's prime GF domain and Symox's [documented finite/algebraic coefficient domains](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/polynomials.md) are useful exact polynomial kernels; they are not evidence of the demanded arbitrary selected extension isomorphisms. Macaulay2 and Singular implement specified finite/algebraic coefficient rings and ring maps, but moving RX07 to those representations introduces a new comparison with the existing scalar and polynomial objects. FLINT/Nemo and PARI finite field arithmetic is already accessible from high-level field implementations.
* For algebraic points, compare [Sage AA/QQbar](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/qqbar.html), [Nemo algebraic closure](https://docs.oscar-system.org/stable/Nemo/algebraic/), and [Sagebrush AlgebraicNumber](https://github.com/sagemathinc/sagebrush/blob/2de564fb314dc3eb2c63d9b87864f3a3803ed4a7/lib/_sage_qqbar.py#L717-L744). All are substantive exact algebraic approaches. Sagebrush retains a root of an irreducible defining polynomial, rational coordinates and complex isolating data. Nemo provides algebraic-closure elements and roots. SymPy AlgebraicNumber/CRootOf and Symox's polynomial domains/isolating interval APIs likewise retain exact algebraic information on specified domains. Symplex supports algebraic and isolated-root polynomial computations, with explicit symbolic decision limitations. PARI number fields and embeddings can implement exact field operations, but do not equate two roots just by their defining polynomial. For the required rational approximation relation, the selected Sage AA value and RealIntervalField with exact_rational endpoints already give a path preserving the exact point and the error inequality. Numeric RR/CC, Arb balls alone, or mpmath approximations alone are not the exact element of the specified field. A replacement must provide both the exact selected embedding and its rational enclosure, not merely numerical accuracy.

Retain the existing Sage field/quotient maps for @0/1 and AA/QQbar for the exact algebraic points of @2. The reason is their actual composition with the existing Sage algebraic/polynomial and module domains, including the enclosure observation, rather than a lack of alternatives. No inference about arbitrary real or complex inputs, or performance comparison of the exact algebraic libraries, is made.
