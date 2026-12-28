# Plan: finite sets and pointed sets with Sage and GAP

## Summary

One backend in Python with Sage and one in GAP serve the same requests. A manifest assigns each request to a backend. Tests start the real process and send it requests of the contract; no test calls a function inside a backend, except the tests of laws, which say so.

## Technical context

- `backends/sage_backend.py` runs with the Python of Sage, `backends/gap_backend.py` starts GAP. Both run in the research image, or with the executables that `CAS_SAGE_PYTHON` and `CAS_GAP_PYTHON` name.
- The contract revision of `contract.pin` is checked out in `.cache/contract/<revision>`. Its directory `python/` provides the frames of the protocol and the forms of values.
- `leaves.json`, `leaves.gap.json` and `leaves.mixed.json` are the three manifests, in the format of the contract. A test that needs a manifest with a conflict makes a changed copy in its temporary directory.
- `scripts/package.py` makes the package that other repositories install: the manifest, `contract.pin` and the compiled backends.

## Rules of CONTRIBUTING.md

| Rule | How it is met |
| --- | --- |
| Leaves are separate | No backend imports another one. `scripts/check_leaf_rules.py` checks this at each commit. |
| Only declared operations | Each claim names an obligation that the contract publishes. |
| No reference to a consumer | Texts and code speak of a client and its request. |
| No invented value | An answer that is not computed is an error of the contract, as listed in FR-006. |

## Decisions

- **A map is stored with its source and target.** Two maps with equal values and different targets are different, and a composite is refused when the middle sets differ.
- **A finite set is described, not enumerated.** Two sets are the same when they have the same description or are the same kept value; equal size is not enough. The iteration order of an engine is never visible in an answer.
- **Returned values are references** that live as long as the contract says. A client that needs the data asks for it.
- **The tests describe mathematics.** Each test names the sets and maps in words, so that a reader can compute the expected value by hand.

## Order

This is a summary of [tasks.md](tasks.md). At each publication of backends,
reuse the manifest audit and actual conformance or scenario runs to populate
the release document required by [SC-003](spec.md#success-criteria).
Match each row to its manifest and a successful run on that release. The
published revision links the document and the retained results. No second
runner computes expected answers.

| Milestone | Tasks | Begins after |
| --- | --- | --- |
| v1.1 | T032, T037, T038, T039, T033 to T036, T010 | nothing |
| v1.2 | T009 | T010 |
| v1.4a | T013, T001 | the statements of cas-dsl 001 T303 are published |
| v1.4b | T002 | T001 |
| v1.5 | T003 | the statements of cas-dsl 001 T304 are published |
| v1.15 | T012 | the lifetime rules of the contract, 002 T003 |
| v1.16 | T004, T011 | T012 |
| v1.17 | T005 | T011 and the derived constructions of the contract, 002 T005 |
| v1.18a | T030, T006 | T005, 091 T010 and contract 002 T006 |
| v1.18b | T031, T007 | T006 and contract 002 T009 via 002 T033, formal 010 T017 and cas-dsl T357 then T183. See [the pin order](research.md). |
| v1.18c | T008 | T007 and the independent trial by cas-dsl T184 |

`contract.pin` changes at most once in each milestone, in its first task.
