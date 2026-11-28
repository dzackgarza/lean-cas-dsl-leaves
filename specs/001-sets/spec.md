# Sets category implementation

Category: `cat.sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

**Formal interface required:** The existing `LeanCategories.Foundation.Mathlib.Sets` declaration; add/verify the registered object Symbols with carrier Lean `String`, its quoted-atom literal and decidable equality, `pow.sets` and `lit.sets.finite_subsets` on that domain, the extent of the selected finite subset as an actual set object with inclusion, membership, equality and `meth.cardinality`. The literal's denotation is a finite subset, not an ordered list.

The current [finite-subset literal declaration](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Catalogue/Semantics/Foundation/FiniteSubsetLiterals.lean)
denotes a point of the power object using `Finset X`. Establish the quoted-atom
domain and the actual selected extent-as-a-set construction with its inclusion
at lean-categories; do not substitute the existing literal's power-object point
for that set object.

**Computational behavior:** An unordered finite literal denotes the set of distinct decoded atoms. Support arbitrary finite collections, including repetitions, reordering and the empty set. The extent is the actual set object with its inclusion into the selected ambient object. Return its cardinal, membership and extensional equality through their declared interfaces.

## Version 1

**Formal interface required:** Sets@0; actual products/coproducts with defining maps, power objects, finite-subset union/intersection/difference, membership, finite cardinality. `lim.sets.product`, `colim.sets.coproduct`, `pow.sets`, `Foundation/PowerSets`, `Foundation/FiniteSubsetLiterals` and the registered finite extents.

**Computational behavior:** Return the actual products/coproducts and their defining maps, and the selected power object. Preserve pair components and coproduct tags. Apply the declared subset operations to their actual ambient object.

## Version 2

**Formal interface required:** Sets@1, Cardinals@1; `obj.sets.fin`, naturals, integers, rationals, residues and residue powers with actual named constructors and presentations; `prop.is_finite`, `graph.sets`, `num.sets.fin`, `mor.sets.fin_rev`, equality/application/composition, terminal, product and pullback cone data.

**Computational behavior:** Return selected finite and named infinite domains, maps with their endpoints, actual terminal/product/pullback data and subsequent map applications. Preserve the zero-factor and empty-domain cases.

## Version 3

**Formal interface required:** Sets@2; actual function domains and graph/lambda maps; powers, comprehensions, named infinite extents, finite subset predicates and registered arithmetic/progression/literal maps. Formalized maps and binder entries, including application and extensionality.

**Computational behavior:** Retain the selected graph/lambda, actual domain, map and lazy exact set description. Execute only demanded computations; support the registered application and extensionality interfaces without eager infinite enumeration.

## Version 4

**Formal interface required:** Sets@3, Rings@1 and actual selected domains for polynomial degree/evaluation/roots/factorization, prime factors, Kähler coordinates, differentiation/primitives and analytic maps/binders; use registered `mor.sets.*` declarations, actual coefficients and dependent hypotheses. Algebra/Polynomials, Differentials, Calculus, RealLimits.

**Computational behavior:** Retain actual coefficients, domains and hypotheses of the selected operations and binders. Return the exact required result, including dependent coordinates/maps, with only the approximation relations explicitly declared by the mathematical interface.

## Version 5

**Formal interface required:** Sets@4 and all previously required typed domains; registered callable/indexed families, full deferred/series/analytic input and output forms, exact/approximate relations and applicable comparison maps.

**Computational behavior:** Carry full callable/indexed, deferred, series and analytic input/result data, preserving captured values and declared exactness/approximation relations.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
