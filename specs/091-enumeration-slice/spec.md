# Enumeration, coordinates and ring operations with Sage

**Status:** required implementation. **Priority:** version 1.
**Owners:** the leaf role of this repository.
**Authority:** the requests, value forms and scenarios of lean-cas-dsl-leaf-contracts [feature 003](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/003-slice-ports/spec.md). The rules for a backend are in [CONTRIBUTING.md](../../CONTRIBUTING.md).

Three backends together enumerate ℤⁿ, and each of them does one thing. `sage-sets` computes the element at a position and the position of an element of an enumerated set. `sage-rings` computes in ℤ, ℚ and their powers. `sage-modules` converts between vectors and coordinates in a chosen basis. No two of them call each other, and only `sage-sets` knows an order of the elements of a set.

## Mathematics

An **enumerated set** is a set `X` with a chosen bijection from `{k ∈ ℕ | k < N}` to `X`, for a natural number `N` or `N = ∞`. The bijection is part of the object. The integers with the order 0, −1, 1, −2, 2, … and the integers with the order 0, 1, −1, 2, −2, … are two enumerated sets with the same underlying set. Sage iterates over `ZZ` in the second order; the published object has the first one.

The `n`-th **power** of an enumerated set `E` has the tuples of length `n` as elements and one published order, which depends on whether `E` is finite. It is described in the section "Positions in enumerated sets" of `api/wire-examples.md` in the contract.

A **based module** is a module with a chosen basis. Its coordinate map is a bijection to a set of tuples. It carries no order of its elements.

## User Scenarios & Testing

### User Story 1 — Enumerate a finite power (Priority: P1)

A client asks for the element at position 4 of ℤ² and receives (−1, −1). It asks for the position of (7, −3) and receives 204. The size of the numbers is limited only by memory.

**Why this priority:** every enumeration of a module with a basis is reduced to it.
**Independent test:** the contract scenarios in `tests/scenarios/rankings/`.
**Acceptance scenarios:**
1. Given a finite set with m elements, when all positions of its n-th power are requested, then the mⁿ elements are pairwise different.
2. Given n = 0, then position 0 holds the empty tuple, and position 1 is refused.
3. Given a new kind of enumerated set in the backend, then its powers are enumerated without a change of the code for powers.

### User Story 2 — Convert between vectors and coordinates (Priority: P1)

A client asks `sage-modules` for the coordinates of a vector in a chosen basis and for the vector with given coordinates.

**Independent test:** the contract scenarios in `tests/scenarios/frames/`.
**Acceptance scenario:** for the basis `b_i = e_{σ(i)}` with σ = (1, 2, 0), the coordinates (5, 6, 7) give (7, 5, 6).

### User Story 3 — Multiply in a module that is given by an action (Priority: P2)

A client describes a module over a power ring by its group and by the matrices through which the ring acts, and asks `sage-modules` for a scalar multiple.

**Independent test:** the contract scenario `module-action.json`.
**Acceptance scenario:** two actions of the ring ℤ² on the group ℤ² give (3, 21) and (10, 21) for the same scalar (2, 3) and the same vector (5, 7); two unit matrices are refused as `malformed`.

### User Story 4 — Extend by a new enumerated set (Priority: P2)

The rational numbers and the functions of finite support are added to `sage-sets` as further objects. `sage-modules` is unchanged by the first and gets two coordinate functions for polynomials with the second.

**Independent test:** the diff of `backends/sage_modules.py` in the task that adds the rational numbers is empty.

## Requirements

- **FR-001** `sage-sets` answers `op.enumerated_sets.ranked.nth` and `op.enumerated_sets.ranked.index_of` for the objects that `leaves.json` registers for it, with the bijections that the contract describes.
- **FR-002** The two functions are inverse to each other on every object, for positions and elements of any size. Their running time for a power is polynomial in the length `n` and in the number of digits of the position.
- **FR-003** The code for a power uses the factor only through its size and its functions for the element at a position and the position of an element.
- **FR-004** Only `sage-sets` registers operations of enumerated sets. `scripts/check_leaf_rules.py` checks this.
- **FR-005** Values are read and written with the functions of the contract. A number that is not a position and a value outside the object are refused as `malformed`; an object that is not implemented is answered with `unsupported`.
- **FR-006** `sage-rings` computes in a power componentwise, with the operations of the factor.
- **FR-007** `sage-modules` keeps the given basis. It returns coordinates in this basis and not in an echelon form of it.
- **FR-008** The iteration order of an engine object is never used as the published order.
- **FR-009** `sage-modules` checks the equations of an action before it multiplies. A family of matrices that is no action is refused as `malformed`.
- **FR-103** This feature carries the original [089 FR-003](../089-core-transport-witnesses/spec.md#requirements) for T032: returned maps remain usable by later requests within the contract lifetime.
- **FR-106** This feature carries the original [089 FR-006](../089-core-transport-witnesses/spec.md#requirements) for T032: a failure returns no value and keeps its distinct classification.

## Success Criteria

- **SC-001** Every contract scenario of a registered object passes.
- **SC-002** For the powers of length at most 3 the first positions agree with a list that the test builds from the definition of the order and sorts itself.
- **SC-003** The element at position 10³⁰ of ℤ² is returned within one second, and its position is 10³⁰.
- **SC-004** A copy of `leaves.json` with an enumeration request registered for `sage-modules` or `sage-rings` is refused by the rule check.
- **SC-103** This feature carries the original [089 SC-003](../089-core-transport-witnesses/spec.md#success-criteria) for T032: the release evidence matches its manifest and exact tested revision.

## Tasks and milestones

| Task | Content | Milestone |
| --- | --- | --- |
| T013 | Contract revision with enumerated sets | v1.7b |
| T001 | Process `sage-sets` and the driver for contract scenarios | v1.7b |
| T002, T003 | Standard finite sets, integers, powers | v1.7b |
| T004 | Laws, owner rule, publication | v1.7b |
| T014 | Contract revision with coordinates, rings and actions | v1.9b |
| T005, T006 | Rings, coordinates | v1.9b |
| T007 | Separation from enumerations | v1.9b |
| T015 | Modules given by an action | v1.9b |
| T008 | Publication | v1.9b |
| T011, T012, T032 | Finite support, polynomials and retained values across requests (T032 carries the original 089 T012 obligation) | v1.14 |
| T009, T010 | Rational numbers | v1.17 |
