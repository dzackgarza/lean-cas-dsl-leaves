# Sets category implementation

Category: `cat.sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**finite extents and maps.**

**Domain.** Explicit finite extents of the quoted-atom set Symbols (Lean String with decidable equality); allow empty sets, repetitions in literals and arbitrary labels. Every map between such finite extents is supplied by a total graph, including its actual domain and codomain. Include identity, composition, application and extensional equality of graphs, and explicit finite bijections.

**Formal inputs.** Foundation/FiniteSubsetLiterals already supplies lit.sets.finite_subsets at a decidable-equality ambient and pow.sets. It denotes a point of a power object. Register the quoted Symbols ambient and atom literal and the actual extent-as-set object with its inclusion, using the existing subobject construction. graph.sets must accept those actual finite extents with its totality/single-valuedness evidence. Use mor.sets.equality at the selected decidable domain. Co-develop Core(Sets), Subobjects(Sets), Core(Subobjects(Sets)) and its predicate targets at these finite domains; their declared methods supply cardinality and membership/equality. A graph does not acquire an unrelated domain merely because its source has equal size.

## Version 1

**finite universal objects.**

Extend version 0 to Fin(n), finite residue carriers ZMod(n), n > 0, and finite extents of these carriers. Include finite products (also the empty product), tagged coproducts, power objects, subsets, direct images, and actual finite set algebra via the Boolean algebra interface. Include the actual projections, injections, inclusion and application of their maps. Use obj.sets.fin, obj.sets.integers_mod, obj.sets.integers_mod_power, lim.sets.product, colim.sets.coproduct, pow.sets, mor.sets.direct_image and the actual finite numeral/graph and equality rows. General finite maps and nested extents reuse version 0's interface. Cardinal powers require the finite restriction of Cardinal.power.

## Version 2

**named countable carriers and finite limits.**

Extend the admitted named set constructors to naturals, integers and rationals, and their required finite products and powers (including products with empty factors). Distinguish finite and countably infinite cardinal results and retain the selected inclusions. Use Foundation/Objects, Morphisms, Finiteness, Algebra/NamedRings and NumberSystems. Implement graph.sets, num.sets.fin, mor.sets.fin_rev, the actual finite product/terminal/pullback cones with both legs and their mediators, and selected finite map equality. FiniteSets and CountableSets supply their actual classifications; only the ranked domain of EnumeratedSets supplies nth. The countable-domain part does not require arbitrary infinite graph enumeration.

## Version 3

**exact algebraic maps on the concrete scalar and module domains.**

**Domain.** Integers, rationals, finite residue rings, integer/rational univariate polynomials, finite-dimensional rational vector spaces, square matrices over rationals and finite residues as admitted by the individual operations. Include actual integer-to-rational and residue coefficient maps, exact finite folds and callable linear/polynomial maps. Ring and module parameters come from their versions; the declared Sets morphisms are still owned here.

**Declared interface.** NumberSystems mor.sets.gcd; Semirings mor.sets.nat_is_prime, nat_prime_factors, nat_multiplicity; require integer prime-element and full normalized integer factorization on nonzero integers (unit, multiset, support, multiplicity, product). Polynomials: obj.sets.polynomials, degrees (WithBot Nat), nonzero_polynomials, polynomial_factorization_data, polynomial_factor_multisets; mor.sets.polynomial_degree, polynomial_factors, polynomial_factorization and its unit/factors/product/map projections, polynomial_roots, polynomial_map, polynomial_own_evaluation and polynomial_selected_evaluation. Add the declared root multiset on nonzero polynomials over the admitted integral domains, with size, support and multiplicity; root support retains its existing type. LinearAlgebra: obj.sets.vectors/matrices/monics, vector_component, tuple_empty/tuple_cons, matrix_rows, matrix_det, matrix_trace, matrix_rank, matrix_charpoly, companion_matrix, matrix_ker, span, span_dim. Bind morphism application/composition and selected equality on these domains; for inverse use the actual Units domain and group inverse. Modules owns actual linear-map construction and action, not the Sets leaf's native scalar map.

**Outputs.** Retain full native exact values, polynomial units and repeated factors, actual coefficient map, dimensioned vectors/matrices, selected subobjects and actual kernel/span/inclusion maps when the declared result calls for them. Finite sums/products use bind.sets.finite_sum/product and the selected additive/multiplicative commutative monoids, with their actual identities, not an untyped host fold. No requirement for general symbolic set predicates precedes these computations.

## Version 4

**exact algebraic numbers and symbolic set/function domains.**

Extend to the selected exact real-algebraic and complex-algebraic points of the actual reals/complexes and their polynomials. Retain the independently declared inclusions, exact algebraic value representation and chosen embeddings. Use NumberSystems mor.sets.complex_re/im/bar/abs, real_sqrt and complex_i, plus the admitted principal complex square root. Implement exact arithmetic through the selected ring/field interfaces, root support and multiset, factorizations and coefficient changes as in version 3 with algebraic coefficients. Add approximation of an exact real by a rational within a supplied positive rational tolerance: selected exact source x, rational q, epsilon and positive delta <= epsilon with |q-x| < delta, as actual result fields. Use the exact linear-order comparison domain.

For sets/functions, admit finite graphs, polynomial and coordinate-linear formulas, arithmetic progressions on integer/natural domains, finite bounds of integer square inequalities, polynomial root/fibre predicates, constant images and the specified prime predicates. Use registered subset/image maps and actual domain evidence; guard and image results retain their ambient and defining maps. Include extensional equality and membership on these specified decidable domains, exact finite sums/products over the admitted algebraic coefficients and their selected monoids. The chosen comparison is of the actual functions/subsets, not their syntax. Arbitrary set or function equality is not claimed decidable. Extend subobject and predicate interfaces concurrently. Include the declared real/complex membership in the selected number-system inclusions.

## Version 5

**polynomial differentials and elementary analytic maps.**

**Domain.** Rational univariate polynomials, their actual Kähler differential module and constant submodule, and the admitted real function expressions of the spike: polynomial functions, sin, cos, exp, the punctured sinc/reciprocal expressions at the selected limit domains, and the specified continuous/smooth functions and intervals. Include function composition/application on these admitted symbolic domains.

**Formal interface.** Algebra/Differentials: kaehler_polynomials, polynomial_differential, kaehler_coordinate/from_coordinate/dx/scale, polynomial_derivative and kaehler_primitives. Use the selected K-linear derivative on the polynomial module for its kernel and the actual constants inclusion; the primitive result is a coset, and a normalized primitive uses the admitted singleton selection. Algebra/Calculus and RealLimits: real_sin/cos/exp/pi, continuous_maps, smooth_maps, bind.sets.integral, convergent_maps, convergent_maps_at_infinity and the corresponding limit binders. Require the actual domain/continuity/convergence/smoothness evidence and coefficient maps, not an engine's assertion of applicability. The selected Taylor map has a formal power-series result (co-develop version 6). Preserve the distinction between a Kähler differential and its scalar coordinate.

## Version 6

**exact callable coefficient families and series.**

Extend the admitted formal series over Z, Q and R at the actual supported coefficient domains. Use obj.sets.power_series, mor.sets.power_series_coefficient, power_series_of_coefficients, taylor_expansion and bind.sets.power_series_sum, with the selected ring and topological additive-monoid parameters. Retain actual callable coefficient data and selected captured values; invoke the finite demanded coefficient computations. Include the actual quotient by (t^n), its projection and coefficientwise ring maps induced by the selected coefficient inclusions. The result of a truncation is a quotient value (or display of that value), not a replacement for the exact infinite series. Support the prescribed n^2 and successor coefficient families, Taylor series of exp/sin and all selected coefficient continuations. Rejection of a nonsummable family uses the declared mathematical admission. This completes the specified series domains, not a claim about all infinite sums.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
