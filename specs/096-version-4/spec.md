# Version 4: native implementations of forms, lattices and research computations

**Depends on:** version 3, [feature 095](../095-version-3/spec.md).

## Purpose

This feature implements the native, computable items of the following categories: forms, lattices and research computations. An implementation may cover a part of an obligation. It states exactly which part, and the audit lists the rest.

## What the version delivers

Use the [programme index](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V4-FORM-A` · v4.2–v4.10, v4.200, v4.400–v4.405 | Bilinear, quadratic, sesquilinear and symplectic forms with values in a module; radicals, orthogonal sums, change of rings; forms relative to a chosen basis; sums of squares. |
| `V4-FORM-B` · v4.30–v4.45, v4.201–v4.205, v4.407–v4.415 | Integral lattices, duals, discriminant groups with their forms, overlattices, isometries, genera and spinor genera, binary quadratic forms, definite and Lorentzian lattices. |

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
