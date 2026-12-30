# Plan: finite sets and pointed sets with Sage and GAP

## Summary

One backend in Python with Sage and one in GAP serve the same requests. A manifest assigns each request to a backend. Tests start the real process and send it requests of the contract; no test calls a function inside a backend, except the tests of laws, which say so.

## Technical context

- `backends/sage_backend.py` runs with the Python of Sage, `backends/gap_backend.py` starts GAP. Both run in the research image, or with the executables that `CAS_SAGE_PYTHON` and `CAS_GAP_PYTHON` name.
- The contract revision of `contract.pin` is checked out in `.cache/contract/<revision>`. Its directory `python/` provides the frames of the protocol and the forms of values.
- `leaves.json`, `leaves.gap.json` and `leaves.mixed.json` are the three manifests, in the format of the contract. A test that needs a manifest with a conflict makes a changed copy in its temporary directory.
- `scripts/package.py` makes the package that other repositories install: the manifest, `contract.pin` and the compiled backends. At T009 the only compiled files are `backends/engine_python.pyc`, `backends/sage_backend.pyc` and `backends/wire.pyc`.

### Planning corrections and publication

[ccf182c](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/ccf182c8051ee615c44b30156105587c2921296b)
and [155a929](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/155a929abee089ae734096f410620450021c798a)
corrected the T009 plan. The [specification](spec.md) explains why
the previous handler passed an invocation to a set constructor and
why each installation must return thirteen successes and zero
mismatches. No change to Sage shipped in those commits.

The [records](records/v1.2.md) give the work and fixed trials.
The [structured plan](plan.json) carries the corresponding task
definitions, requirements and dependency order. Spec Kit renders the
[task list](tasks.md) from that plan and the workflow states.
The import at 71a156b omitted T032 through T041 and used an earlier
T010. The correction keeps all 25 unit numbers and task IDs from
[the published list](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/155a929abee089ae734096f410620450021c798a/specs/089-core-transport-witnesses/tasks.md).
The headings use a U prefix and zero padding except for Unit 4.
T041 compares the entire T035 block with the [original Unit 4](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/a053e2f/specs/089-core-transport-witnesses/tasks.md#unit-4-t035).
Its number stays `4` and the agent class appears once in the task
description, as in the published block. The [renderer](https://github.com/dzackgarza/ai/commit/23916eb695318be1e352f22d131b73c729524f17)
preserves that spelling. The eleven earlier task definitions match
the last authored list. The headers carry the original time limits,
including the thirteen half-hour limits, and the twelve existing
generated-token limits. No state changes here.

T010 landed at [30e4edb](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11#issuecomment-8175849778).
T009 requires that result. Its limits are three hours and 14,571 generated
tokens. The [record](records/v1.2.md) and U07 agree on both limits.

The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

### Starting Sage from the published manifest

[T009](records/v1.2.md) keeps the [engine loader](../../backends/engine_python.py).
The source command is `python3 backends/sage_backend.py`. If that
interpreter lacks Sage, the loader can restart it in the image. The
package starts with the compiler's interpreter and imports the same
loader and wire helper. The [packager](../../scripts/package.py) reads
Python import statements with the standard library's `ast` module. It
follows each local helper once. A filename in a string, an imported
symbol or an alias cannot add another file. The backend imports two
local helpers. Compile all three files. Start one fresh container. Its private
`/tmp` holds the entire trial. Refuse a file, directory or link at
`/tmp/package` there before the first request. Never
reuse or delete a previous package to pass. Check the exact inventory and the packager's
summary before asking the installed program the same thirteen questions.
The push hook must exercise the source on the outgoing commit after
the workflow creates it. Require status 0 and all thirteen successes.

The loader at this revision does not yet honor an explicit interpreter.
[000 T001](../000-feedback-loop/records/v1.3.md) changes it and checks
the original arguments, a selected executable and refusal of an invalid
one. Removing the loader at T009 would leave those tests without a caller.

## Rules of CONTRIBUTING.md

| Rule | How it is met |
| --- | --- |
| 1. Leaves are separate | T033 follows imports and file references through reachable helpers. |
| 2. Only declared operations and inputs | T034 checks names up to the first `#` against the contract export. |
| 3. Handlers and registrations agree | T035 compares complete keys and operations per started file, reporting keys it cannot read. |
| 4. No reference to a consumer | T034 finds every refused name in source text, including comments and helpers. |
| 5. Values cross the boundary only through the contract | T036 reports the listed imports and file writes outside temporary paths. |
| No invented value | An answer that is not computed is an error of the contract, as listed in FR-006. |

T010 uses the T032 reader and example for [one commit check](spec.md#what-a-contributor-sees-at-commit). It loads the pinned declarations or a specified contract directory, prints findings in rule order and fails on any finding. Its self-test compares the unchanged example and every single mutation without repository or network access.

## Decisions

- **A map is stored with its source and target.** Two maps with equal values and different targets are different, and a composite is refused when the middle sets differ.
- **A finite set is described, not enumerated.** Two sets are the same when they have the same description or are the same kept value; equal size is not enough. The iteration order of an engine is never visible in an answer.
- **Returned values are references** that live as long as the contract says. A client that needs the data asks for it.
- **The tests describe mathematics.** Each test names the sets and maps in words, so that a reader can compute the expected value by hand.

## Which change introduced the handler check?

The preparation of T035 used two recorded steps of run `705b4ace`.
[Revision of the specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/a47ef428596e5f0fb4e44b2c19c42e8121286dc1)
fixed the messages and the budget in 089. The
[repair after analysis](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/f78a36ca896c2d88ad70d808f8660c3f7487ea3f)
corrected the order across 089, 091, 092 and 093. Both precede binding.
Compare their `Spec-Kit-Step` trailers with the
[execution of T035](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/a053e2f7415d78100f451db05b71cabb48e1b860).
Only that commit carries `Spec-Kit-Tasks: T035`. It adds
`scripts/leaf_rules/rule3.py`, checks the task in this feature and includes
the two [timing records published by the workflow](https://github.com/dzackgarza/ai/blob/64e9fbd0/spec-kit/workflows/README.md#L354-L363).

T041 restores the [original check of the large request](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/ec0e8dfafefa5faa693680ad6f4e273cb3200f5b/specs/092-closing-category/records/v1.19.md#L93)
alongside the full comparison. The ten seconds apply to the request in
`test_large`. The backend has no new runtime timeout. The check still
belongs to [092 T001](../092-closing-category/records/v1.19.md).

## Order

This is a summary of [tasks.md](tasks.md). At each publication of backends,
reuse the manifest audit and actual conformance or scenario runs to populate
the release document required by [SC-003](spec.md#success-criteria).
Match each row to its manifest and a successful run on that release. The
published revision links the document and the retained results. No second
runner computes expected answers.

| Milestone | Tasks | Begins after |
| --- | --- | --- |
| v1.1 | T032, T037, T038, T039, T033, T034, T040, T035, T041, T036, T010, T009 | the checked rule units precede the cardinality backend; the whole result answers cardinality through the public contract |
| v1.1a | T043 | T009. The installation includes only imported helpers. |
| v1.1b | T044 | T043. The [release](../../docs/releases/v1.2.md) identifies both trials and the package inventory. |
| v1.4a | T013, T001, T002, T003 | T013 verifies the held statements of cas-dsl 001 T303 and T304. The combined outcome includes finite and pointed sets, maps, sums, products and their returned universal maps |
| v1.16 | T004, T011 | the retained-value qualification in 091 T032 and the held cas-dsl 001 T221 checked at T004 |
| v1.18a | T005, T030, T006 | T011, the derived constructions of contract 002 T005, 091 T010 and contract 002 T006. The complete core claims and derived constructions are checked together. |
| v1.18b | T031, T007, T008, T042 | T006 and contract 002 T009 via 002 T033, formal 010 T017 and cas-dsl T357 then T183. The candidate is compared against the frozen core and qualified with real-engine CI before cas-dsl T184 runs the independent trial. |

`contract.pin` changes at most once in each milestone. The retained-value pin
is owned by 091 T032 in v1.14; T030 owns the next pin in v1.18a and T031 in v1.18b.
The [T009 commit](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/daf51ffc60842f2c9bd45ffef0cf8b2fceae9e44) completes v1.1. It serves cardinality requests through both installations and preserves the earlier rule checks. The release document and original trials retain their v1.2 names.
