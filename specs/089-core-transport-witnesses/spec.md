# Feature specification: the first backends, for finite sets and pointed sets

**Records:** [records/](records/) contains one file for each milestone, with every task. A task counts as done by its commit and its checks, not by this text.
**Interface:** the requests, the forms of values and the rules of the protocol are those of [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/tree/main/specs/002-core-functorial-transport), at the revision in `contract.pin`. The definitions of the objects and operations are those of [lean-categories](https://github.com/dzackgarza/lean-categories).
**Authority:** [#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)

## Purpose

The backends of this feature compute with finite sets, maps between them, disjoint unions, products and sets with a chosen point. They are small on purpose. They show on simple mathematics that a backend can be written, tested and exchanged with the published interface as its only knowledge of the outside. The larger categories are built on the same interface.

In this text a *client* is any program that starts a backend and sends requests of the contract. A backend knows no particular client.

## Reading a checkout for the five leaf rules

A rule author needs to distinguish programs from helpers without starting a process or importing a backend. The checks share one reading of the checkout so that each sees the same source and the same assignment of operations. A fresh read after an edit needs no cache reset or running engine.

Given a repository root and the text of the exported `api/declared-ports.json`, `read_tree(root, declared_ports)` returns the following information.

- Each `backends/*.py` file has its original text and parsed syntax, keyed by sorted relative path. A helper is available for inspection even when no entry starts it.
- Each manifest entry names exactly one of those paths among its arguments. Options such as `-B` do not change the match. For each started path, in sorted order, the caller gets all the entry names that start it.
- Registrations keep their manifest order and identify the operation, input and backend. The declared names are the values of `id` throughout the supplied JSON, including objects inside lists.

In the [T032 example](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/bd32c9d1f349b59edb99edf442bb9640ea2fda95/specs/089-core-transport-witnesses/records/v1.1.md#L68-L193), `changed_tree()` gives two started programs and a third source, the codec. Pointing both entries at alpha gives one started path with two names. Zero or multiple matching arguments raise `ValueError` naming the entry. A registration for an unknown backend raises `ValueError` naming that backend. After fixing the manifest, the caller reads it again. The original snapshot stays unchanged.

This follows Python's [syntax-only parse](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/ast.py#L33-L52) and [JSON document reader](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/json/__init__.py#L299-L359). The individual rules interpret these data. T010 runs the five checks together.

## User scenarios

### User Story 1 — Use a returned map (Priority: P1)

A client asks for a finite set, a map, a disjoint union or a product, and uses the returned values as arguments of the next request.

**Independent test:** the contract scenarios of the registered requests, run against the started process.
**Acceptance scenario:** for f = {0 ↦ 1, 1 ↦ 0} and g = {0 ↦ 0, 1 ↦ 1, 2 ↦ 0} the returned composite f ∘ g has the values 1, 0, 1. The projections of a product and the universal map into it are maps that later requests accept.

### User Story 2 — Keep the chosen point (Priority: P1)

A client builds the set {0, 1} once with the point 0 and once with the point 1.

**Independent test:** `tests/public_contracts/test_core_transport.py`.
**Acceptance scenario:** the exchange of 0 and 1 is a map from the first pointed set to the second one. The identity of {0, 1} is refused for the same two pointed sets, because it does not send the point 0 to the point 1.

### User Story 3 — Exchange the engine (Priority: P1)

A person who deploys the backends chooses for each operation whether Sage or GAP computes it.

**Independent test:** the same tests with the manifests `leaves.json`, `leaves.gap.json` and `leaves.mixed.json`.
**Acceptance scenario:** all three manifests give the same values. No program contains the name of the engine that another program uses.

### User Story 4 — Add an operation without a change of older code (Priority: P2)

A new construction is published after the backends were written. If it is composed of operations that are already served, no backend changes. If it needs a new operation, one function and its claim are added.

**Independent test:** the difference between the revision before the addition and the one after it.
**Acceptance scenario:** the difference contains added lines only.

### Edge cases

The empty set and maps from it; the empty product, which has one element; two different points of one set; a map that does not preserve the point; a reference to a value of another process, or to a value that was released; an operation or an object that no backend serves; an engine that is not installed.

## Requirements

- **FR-001** Every argument of a request is a value of the contract or a value that an earlier request returned. No backend needs data that another backend keeps for itself, and no backend starts or imports another one.
- **FR-002** Free pointing and forgetting the point are composites that the formal library publishes. A backend serves the operations in them and has no function for a composite.
- **FR-003** The maps of a product, of a disjoint union and of their universal properties are returned as values that every later request accepts, within the lifetime that the contract defines.
- **FR-004** Sets and maps of Sage and of GAP satisfy the same tests at the same public interface. The choice of the engine is data in a manifest.
- **FR-005** A construction that is derived from served operations needs no new claim and no new line of a backend.
- **FR-006** A violation of the protocol, a malformed value, an unsupported request and an engine that is not available are four different answers. None of them is a value.
- **FR-007** A new operation is added by a new function and a new claim. Older functions and older claims stay unchanged.
- **FR-008** The final revision is compared with the revision before the additions, from a fresh clone. The comparison is a check that a command runs.

## Success criteria

- **SC-001** Every contract scenario of a claimed request passes for each manifest that claims it.
- **SC-002** Replacing the engine changes a manifest and no program. The diagonal of a pointed set and the category of arrows of pointed sets are computed by both engines on unchanged backends.
- **SC-003** For each published revision the release document lists every claim with its region, and all of them have run on that revision.
- **SC-004** The difference between the revision before the independent additions and the final one contains additions only.

## Tasks and milestones

| Task | Content | Milestone |
| --- | --- | --- |
| T032 | The reader of files and manifest for the leaf rules | v1.1 |
| T033 to T036 | The leaf rules 1 to 5, one file for each | v1.1 |
| T010 | The five rules for a leaf, checked at each commit | v1.1 |
| T009 | Cardinality through the contract; the compiled package | v1.2 |
| T013 | The published protocol for the cardinality backend | v1.4a |
| T001 | Finite sets and maps in Sage | v1.4a |
| T002 | Disjoint unions and products in Sage | v1.4b |
| T003 | Pointed sets in Sage | v1.5 |
| T012 | Lifetime and transfer of returned values | v1.15 |
| T004, T011 | The same operations in GAP; three manifests | v1.16 |
| T005 | Derived constructions on unchanged backends | v1.17 |
| T006, T007, T008 | Publication, additions, comparison | v1.18 |

The feature [000](../000-feedback-loop/spec.md) gives the command for one test case and the checks at commit and push; its milestone v1.3 comes before T013.

## What this feature does not claim

It does not implement the whole category of finite sets, and no text calls a category finished because these operations run. An operation that no claim covers is reported as open by the audit of the contract.
