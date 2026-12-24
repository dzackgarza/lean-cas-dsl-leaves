# Version 3: native implementations of algebras, presented groups, commutative algebra, topology, geometry

**Depends on:** version 2, [feature 094](../094-version-2/spec.md).

## Purpose

This feature implements the native, computable items of the following categories: algebras, presented groups, commutative algebra, topology, geometry. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

| Milestones | Mathematics |
| --- | --- |
| v3.3–v3.11 | Constructions on sets, orders, cardinals and monoids that version 2 does not need: ordinal functions beyond the basic arithmetic, dualities and completions of ordered sets, list and polynomial functors, finite selections, free magmas. |
| v3.12–v3.22 | Groups given by generators, permutations, matrices, presentations or polycyclic data; group extensions; crossed modules; free products with amalgamation, special subgroups and classifications of actions. |
| v3.23–v3.42 | The classes of integral domains from unique factorization to Euclidean; local and Noetherian rings; polynomial and power series rings; number fields and function fields; ordered and valued fields; real numbers with enclosures. |
| v3.43–v3.53 | Classes of modules and what distinguishes them: chain conditions, simple and semisimple modules, projective, injective and flat modules; tensor, symmetric, exterior and divided powers; Ext and Tor; localization and completion; extension of scalars as a fibration. |
| v3.54–v3.62 | Algebras over a commutative ring, commutative and associative algebras, structure constants for a chosen basis, bimodules. |
| v3.63–v3.74 | Bialgebras, Hopf algebras and coalgebras; graded, filtered and super modules; complexes and homology; modules over a group. |
| v3.75–v3.77 | Categories, functors, natural transformations and adjunctions as objects of computation. |
| v3.78–v3.85 | Topological, Hausdorff, compact, metric, complete and uniform spaces; topological commutative monoids; infinite sums. |
| v3.86–v3.94 | Schemes, schemes over a ring, affine and projective schemes with chosen equations, varieties, quasi-coherent sheaves, divisors and line bundles. |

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
