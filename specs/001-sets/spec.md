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

**Selected dependencies:** Co-develop the finite restrictions of Subobjects(Sets), Core(Subobjects(Sets)) and its point/subset predicate targets, Core(Sets) and Cardinals. These are the declared membership, equality and cardinality routes; they do not require completed Sets@2. Include finite functions between the actual extents with domain, codomain, graph, application, identity and composition, using the admitted arrow interface.

**Computational behavior:** An unordered finite literal denotes the set of distinct decoded atoms. Support arbitrary finite collections, including repetitions, reordering and the empty set. The extent is the actual set object with its inclusion into the selected ambient object. Return its cardinal, membership and extensional equality through their declared interfaces. Retain whole finite maps, including maps on empty extents; verify inverse compositions on an actual bijection.

## Version 1

**Formal interface required:** Sets@0; actual products/coproducts with defining maps, power objects, finite-subset union/intersection/difference, membership, finite cardinality. `lim.sets.product`, `colim.sets.coproduct`, `pow.sets`, `Foundation/PowerSets`, `Foundation/FiniteSubsetLiterals` and the registered finite extents.

**Computational behavior:** Return the actual products/coproducts and their defining maps, and the selected power object. Preserve pair components and coproduct tags. Apply the declared subset operations to their actual ambient object.

## Version 2

**Formal interface required:** Sets@1, Cardinals@1 on selected finite/countable forms, and the relevant CountableSets and EnumeratedSets interfaces; `obj.sets.fin`, naturals, integers, rationals, residues and residue powers with actual named constructors and presentations; `prop.is_finite`, `graph.sets`, `num.sets.fin`, `mor.sets.fin_rev`, equality/application/composition, terminal, product and pullback cone data.

**Computational behavior:** Return selected finite and named infinite domains, maps with their endpoints, actual terminal/product/pullback data and subsequent map applications. Preserve the zero-factor and empty-domain cases.

## Version 3

**Formal interface required:** Sets@2 and the selected Rings@0/1, CommutativeRings@0/1 and Modules@0 interfaces for exact integer/rational/residue, polynomial and matrix inputs. Include their actual function domains, graphs, application, composition and extensionality; integer gcd, prime factorization with units and multiplicities, primality; polynomial evaluation, degree and factorization data over integers and rationals; matrix determinant, trace, characteristic polynomial, rank, inverse on its admitted units domain, kernel and span maps. These are Sets-owned morphisms in NumberSystems, Semirings, Polynomials and LinearAlgebra; their ring/module parameters are dependencies, not a transfer of ownership.

**Computational behavior:** Retain the selected maps and coefficient/input domains, exact results and all declared dependent outputs. Develop with the early polynomial/matrix parents and ordinary module maps, without waiting for general symbolic comprehensions or calculus.

## Version 4

**Formal interface required:** Version 3 extended to all previously required powers, comprehensions, named infinite extents and finite subset predicates on their admitted domains, arithmetic/progression/literal maps, graph/lambda maps, formalized maps and binder entries. Add the selected exact algebraic real/complex values, polynomial roots and factorization in the required extension fields, Kähler coordinates, differentiation and primitive data, and analytic maps/binders (Algebra/Polynomials, Differentials, Calculus, RealLimits).

**Computational behavior:** Retain the selected graph/lambda, actual domain, map and lazy exact set description. Support registered application and extensionality without eager infinite enumeration. Carry actual coefficients, dependent coordinates/maps and declared exactness/approximation relations. Distinguish root support from the multiset of roots with multiplicity, and a primitive coset from a selected primitive. For a derivative kernel retain the actual linear map and its submodule. Carry exact algebraic values, conjugation, modulus and rational approximation with the declared positive tolerance. Execute the exact algebraic and symbolic workloads independently as their input interfaces become available.

## Version 5

**Formal interface required:** Sets@4 and all previously required typed domains; registered callable/indexed families, full deferred/series/analytic input and output forms, exact/approximate relations and applicable comparison maps.

**Computational behavior:** Carry full callable/indexed, deferred, series and analytic input/result data, preserving captured values and declared exactness/approximation relations. Include selected series truncation, coefficient extraction and actual inclusion/comparison maps. Indexing uses the selected enumeration; countability alone does not supply an index.

## Implementation and verification

Use the existing engine's native routines through the public contract; exercise the registered constructors, operations, structural actions and complete dependent results at the stated domains, including later uses. Formal-only obligations use the registered formal path. The independent public DSL acceptance belongs to the kernel owner.
