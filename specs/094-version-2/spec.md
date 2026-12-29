# Version 2: native implementations of the ordinary categories: sets, orders, groups, rings, modules

**Depends on:** version 1: features 089 and 091 to 093 of this repository.

## Purpose

This feature implements the native, computable items of the following categories: sets, orders, groups, rings, modules. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

Use the [programme index](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V2-SETS-A` · v2.30–v2.32, v2.200, v2.400–v2.406 | All sets and all maps: composition, equality, products, coproducts, equalizers, coequalizers, fibre products, pushouts, limits and colimits of small diagrams, exponentials, images; the category of arrows. |
| `V2-SETS-B` · v2.34–v2.38, v2.201–v2.202, v2.204, v2.407 | Isomorphisms of sets; cardinals with sum, product and power; operations that need finiteness; subobjects, their Boolean operations, and predicates on points and on subsets. |
| `V2-SETS-C` · v2.39–v2.41, v2.205–v2.206, v2.408 | Sets over and under a fixed set, pointed sets and their adjunctions, sets with an endomorphism. |
| `V2-SETS-D` · v2.42–v2.44, v2.207, v2.409–v2.410 | The order of cardinalities; countable sets, where an enumeration exists; enumerated and listed sets, where one is chosen; maps that preserve positions. |
| `V2-SETS-E` · v2.46–v2.47, v2.208, v2.411 | Quotients by relations, injective maps, relations, partial maps, diagrams of sets. |
| `V2-ORD-A` · v2.50–v2.56, v2.212–v2.214, v2.412–v2.413 | Preorders, partial and linear orders, well-orders with ordinal arithmetic, Boolean algebras. |
| `V2-GRP-A` · v2.57–v2.63, v2.215, v2.414–v2.416, v2.420 | Magmas, semigroups and monoids, written multiplicatively and additively; free monoids and presentations. |
| `V2-GRP-B` · v2.64–v2.70, v2.216–v2.219, v2.417–v2.419 | Groups and abelian groups; subgroups, normal subgroups and quotients; actions, orbits, stabilizers and torsors; arrows of groups. |
| `V2-RNG-A` · v2.72–v2.76, v2.221, v2.421–v2.425 | Semirings, rings, commutative rings, division rings and fields; units, characteristic, localization, the ring of integers. |
| `V2-RNG-B` · v2.224 | Ideals and their operations; ideals with chosen generators; Gröbner bases for a chosen monomial order; finite fields. |
| `V2-MOD-A` · v2.78–v2.80, v2.82, v2.84, v2.225–v2.226, v2.228, v2.426–v2.434 | All modules over a ring and all linear maps: kernels, cokernels, direct sums and products, Hom and tensor product, change of rings; free modules on a set with their universal property. |
| `V2-MOD-B` · v2.86–v2.92, v2.229–v2.231, v2.436–v2.440 | Modules with a chosen basis, coordinates, free and finitely generated modules, matrices relative to chosen bases, normal forms, decompositions over a principal ideal domain. |
| `V2-MOD-C` · v2.93–v2.96, v2.98, v2.100–v2.105, v2.232–v2.233, v2.237, v2.239–v2.241, v2.444–v2.447 | Submodules and quotient modules with their lattice operations; isomorphisms of modules and their invariants; modules with a point; finitely presented modules and presentations; endomorphisms and their normal forms; vector spaces. |

## Requirements

- **FR-001**: Every native item with a computable value has an implementation. The engine is the first of Sage, GAP, PARI, Singular, Oscar, Macaulay2, SymPy and the other free systems that the `engines:` line of the item names; an item without an engine has an implementation of the method of its `compute:` line. An item that only forgets or copies data, and a theorem, needs no implementation; the kernel applies it.
- **FR-002**: Each implementation has one claim in `leaves.json`. The region of the claim holds exactly the inputs on which the implementation returns the correct value, and the claim names the class of maps on which it does. A region with unfinished work is listed under `inProgress`, and every other region stays undeclared. A claim on a part of an obligation is a complete result.
- **FR-003**: The blocks of each category in the output of `cas-peer audit leaves.json` are committed as `audits/<category>.txt`.
- **FR-004**: An implementation uses only the text in `api/` of the pinned contract. It computes its value from the input and contains no table of expected answers.

## Success criteria

- **SC-001**: `cas-peer audit leaves.json` exits 0 at the end of every milestone.
- **SC-002**: Every scenario on a claimed region passes in the conformance run.
- **SC-003**: No claim is withdrawn between two milestones without a correction that explains it in `audits/`.

## Out of scope

Derived items and items whose `compute:` line begins "not computable" need no implementation. Speed is measured but is not a condition of a claim.
