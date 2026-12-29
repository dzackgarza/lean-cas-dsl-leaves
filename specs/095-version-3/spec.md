# Version 3: native implementations of algebras, presented groups, commutative algebra, topology, geometry

**Depends on:** version 2, [feature 094](../094-version-2/spec.md).

## Purpose

This feature implements the native, computable items of the following categories: algebras, presented groups, commutative algebra, topology, geometry. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

Use the [programme index](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V3-SET` · v3.3–v3.11, v3.200–v3.214, v3.400–v3.405 | Constructions on sets, orders, cardinals and monoids that version 2 does not need: ordinal functions beyond the basic arithmetic, dualities and completions of ordered sets, list and polynomial functors, finite selections, free magmas. |
| `V3-GRP` · v3.12–v3.22, v3.215–v3.219, v3.406–v3.411 | Groups given by generators, permutations, matrices, presentations or polycyclic data; group extensions; crossed modules; free products with amalgamation, special subgroups and classifications of actions. |
| `V3-RNG` · v3.23–v3.42, v3.220–v3.222, v3.224–v3.234, v3.412–v3.426 | The classes of integral domains from unique factorization to Euclidean; local and Noetherian rings; polynomial and power series rings; number fields and function fields; ordered and valued fields; real numbers with enclosures. |
| `V3-MOD` · v3.43–v3.51, v3.53, v3.235–v3.239, v3.242, v3.427–v3.435, v3.437–v3.438, v3.440 | Classes of modules and what distinguishes them: chain conditions, simple and semisimple modules, projective, injective and flat modules; tensor, symmetric, exterior and divided powers; Ext and Tor; localization and completion; extension of scalars as a fibration. |
| `V3-ALG-A` · v3.54–v3.62, v3.443–v3.447 | Algebras over a commutative ring, commutative and associative algebras, structure constants for a chosen basis, bimodules. |
| `V3-ALG-B` · v3.63–v3.74, v3.244–v3.245, v3.247–v3.249, v3.448–v3.455 | Bialgebras, Hopf algebras and coalgebras; graded, filtered and super modules; complexes and homology; modules over a group. |
| `V3-CAT` · v3.75–v3.77, v3.251, v3.456–v3.458 | Categories, functors, natural transformations and adjunctions as objects of computation. |
| `V3-TOP` · v3.78–v3.85, v3.253–v3.258, v3.459–v3.462 | Topological, Hausdorff, compact, metric, complete and uniform spaces; topological commutative monoids; infinite sums. |
| `V3-GEO` · v3.87–v3.94, v3.259–v3.262, v3.463–v3.465 | Schemes, schemes over a ring, affine and projective schemes with chosen equations, varieties, quasi-coherent sheaves, divisors and line bundles. |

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
