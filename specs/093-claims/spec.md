# Claims of the Sage backends

**Status:** required implementation. **Priority:** version 1, milestones v1.11 and v1.12.
**Owners:** the leaf role of this repository.
**Authority:** the form and the meaning of a claim are defined in [claims.md](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/docs/claims.md) of the contract repository. The operations, their laws and the regions are in its directories `api/obligations/` and `api/regions/`, and the pairs of functors that need an answer in `api/routes/`.

`leaves.json` states for each operation on which part of its domain a program of this repository computes it. A client learns from the file what it can ask, before it sends a request.

## Mathematics

An operation is defined on a category, for example "the number of elements" on all sets. A program computes it on a subcategory, for example on the finite sets with bijections. The subcategory is given by a published property of the objects and a published class of maps between them. A claim names the operation, the property, and the class of maps at which the values are computed too.

A claim is false if one object of the region has a wrong answer or no answer. For this reason a program first covers every form in which an object of the region can be sent, and then the claim is written.

Two functors can send the same object to different objects of one category. A ring `R` gives the magma `(R, +)` and the magma `(R, ·)`. A request for the operation of such a magma names the functor. An algebra `A` over `R` gives the module `A` over `R` and the module `A` over itself. A request names the functor here too, and in addition the manifest says which of the two an expression without a name means.

## User stories

1. **Read what is covered (P1).** A client runs `cas-peer audit leaves.json` and sees the covered and the open regions of every operation. *Independent test:* the output for the committed file has no region in the state `undetermined`.
2. **Work with residues (P1).** A client enumerates (ℤ/5)³ and converts between vectors and coordinates in a chosen basis. *Independent test:* position 7 holds (0, 1, 2) and position 124 holds (4, 4, 4).
3. **Take the first elements (P1).** A client asks for the first `m` elements of an infinite enumerated set and uses the answer as a finite enumerated set. *Independent test:* the first five integers are 0, −1, 1, −2, 2, and position 2 of this finite set holds 1.
4. **Name the operation of a ring (P1).** A client asks for the operation of the additive and of the multiplicative magma of ℤ/6. *Independent test:* 2 and 3 give 5 and 0.
5. **Read which module an algebra means (P1).** A client reads the answer in the manifest or in the audit. *Independent test:* without the entry the manifest is refused with E13.

## Requirements

- **FR-001** `leaves.json` has format 3. Every request of an obligation is offered by a claim, and a registration remains only for an operation without obligation.
- **FR-002** A claim names a published region on which the program answers for every constructor listed in `api/regions/`, with all its parameters. Where a program lacks a constructor, the claim is restricted by `forms`.
- **FR-003** `arrows` names a class of maps only where the program computes the values at all maps of this class.
- **FR-004** `sage-sets` computes the residues modulo `m`, the finite sets given by a list of elements, and the first `m` elements of every enumerated set.
- **FR-005** `sage-modules` gives coordinates over every coefficient ring that a request can contain. No division and no ideal of the ring is needed for this.
- **FR-006** `sage-rings` computes in ℤ/m, and it computes the operation of a magma of a ring for the functor that the request names. It refuses a request without a functor.
- **FR-007** Requests about positions, and claims on enumerated sets, belong to `sage-sets` only.
- **FR-008** The rule check refuses a manifest that `cas-peer audit` does not admit.
- **FR-009** Every pair of functors that starts at a category which the manifest offers, and for which the contract shows no published answer, has an entry in `answers`.

## Success criteria

- **SC-001** `cas-peer audit leaves.json` exits 0 with `undetermined 0` and `doubly-covered 0`.
- **SC-002** `cas-peer run --manifest leaves.json` on the directory `tests/scenarios/laws` of the contract checkout prints no line that begins with `failed`.
- **SC-003** The tests that passed before the change of the format pass after it, and no program file changes in the commit that changes the format.
- **SC-004** A copy of the manifest with a claim of `046.nth` for `sage-modules` is refused by the rule check.

## Edge cases

- The product of ℤ and the empty set is finite, with no element. Its cardinality is 0, although one factor is infinite.
- `m = 1`: the ring ℤ/1 has one element, which is both its zero and its unit.
- The first `m` elements of a set with fewer elements are all its elements. For `m = 0` the answer is the empty tuple.
- The power with exponent 0 has one element, also over ℤ.

## Tasks and milestones

| Task | Content | Milestone |
| --- | --- | --- |
| T004 | The contract revision with claims | v1.11a |
| T001 | Residues, listed sets, initial segments, coordinates over every ring | v1.11b |
| T002 | The manifest as claims, the check of the audit, publication | v1.11b |
| T005 | The contract revision with parallel functors | v1.12a |
| T006 | The ring ℤ/m and the two magmas of a ring | v1.12b |
| T003 | The module of an algebra and the answer for its two readings, publication | v1.12b |
