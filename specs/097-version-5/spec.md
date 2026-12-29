# Version 5: native implementations of the Sage families, comparison and closing obligations

**Depends on:** version 4, [feature 096](../096-version-4/spec.md).

## Purpose

This feature implements the native, computable items of the following categories: the Sage families, comparison and closing obligations. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

Use the [programme index](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V5-FAM-ORD` · v5.1–v5.10, v5.520–v5.522, v5.1000–v5.1005 | Semilattices and lattices in the sense of order theory, frames, graded and locally finite posets. |
| `V5-FAM-SGP` · v5.11–v5.15, v5.523, v5.1006 | Inverse, finite and generated semigroups, quasigroups, ordered monoids. |
| `V5-FAM-ALG` · v5.16–v5.26, v5.524–v5.531, v5.1007–v5.1009 | Finite-dimensional, semisimple, quaternion, cluster, Jordan, diagram and differential graded algebras; Hopf algebras of combinatorics. |
| `V5-FAM-LIE` · v5.28–v5.53, v5.532–v5.542, v5.1010–v5.1018 | Root systems, Weyl and Coxeter groups, Lie and Kac–Moody algebras, Hecke algebras, quantum groups, crystals and representations. |
| `V5-FAM-GRA` · v5.55–v5.66, v5.543–v5.546, v5.548–v5.553, v5.1019–v5.1025 | Graphs, networks, matroids, designs, codes, automata, games, propositional formulas. |
| `V5-FAM-TAB` · v5.67–v5.81, v5.554–v5.562, v5.1026–v5.1028 | Partitions, compositions, words, tableaux, trees, symmetric functions, species. |
| `V5-FAM-CVX` · v5.82–v5.85, v5.563–v5.565, v5.1029 | Polyhedra, cones, fans, lattice polytopes, linear and conic programs. |
| `V5-FAM-ALGGEO` · v5.472–v5.480, v5.582–v5.583, v5.1037–v5.1039 | Curves, surfaces, abelian and toric varieties, vector bundles, stacks, Hodge structures. |
| `V5-FAM-NUM` · v5.86–v5.91, v5.566–v5.573, v5.1030–v5.1031 | Elliptic curves, modular forms and symbols, L-functions, Drinfeld modules, Dirichlet characters. |
| `V5-FAM-TOP` · v5.481–v5.497, v5.584–v5.589, v5.1040–v5.1046 | Simplicial sets and complexes, CW complexes, knots, manifolds, smooth maps, Lie groups. |
| `V5-FAM-ANA` · v5.92–v5.99, v5.574–v5.581, v5.1032–v5.1036 | Special functions, differential equations, transforms, probability, symbolic expressions. |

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
