# Version 5: native implementations of the Sage families, comparison and closing obligations

**Depends on:** version 4, [feature 096](../096-version-4/spec.md).

## Purpose

This feature implements the native, computable items of the following categories: the Sage families, comparison and closing obligations. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

| Milestones | Mathematics |
| --- | --- |
| v5.1–v5.10 | Semilattices and lattices in the sense of order theory, frames, graded and locally finite posets. |
| v5.11–v5.15 | Inverse, finite and generated semigroups, quasigroups, ordered monoids. |
| v5.16–v5.26 | Finite-dimensional, semisimple, quaternion, cluster, Jordan, diagram and differential graded algebras; Hopf algebras of combinatorics. |
| v5.27–v5.54 | Root systems, Weyl and Coxeter groups, Lie and Kac–Moody algebras, Hecke algebras, quantum groups, crystals and representations. |
| v5.55–v5.66 | Graphs, networks, matroids, designs, codes, automata, games, propositional formulas. |
| v5.67–v5.81 | Partitions, compositions, words, tableaux, trees, symmetric functions, species. |
| v5.82–v5.85 | Polyhedra, cones, fans, lattice polytopes, linear and conic programs. |
| v5.472–v5.480 | Curves, surfaces, abelian and toric varieties, vector bundles, stacks, Hodge structures. |
| v5.86–v5.91 | Elliptic curves, modular forms and symbols, L-functions, Drinfeld modules, Dirichlet characters. |
| v5.481–v5.497 | Simplicial sets and complexes, CW complexes, knots, manifolds, smooth maps, Lie groups. |
| v5.92–v5.99 | Special functions, differential equations, transforms, probability, symbolic expressions. |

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
