# Role: leaf

You connect existing mathematical software, such as Sage or GAP, to a published interface, with as little code as possible. This file is all you need besides the record of your task and the files that it names. Your task is one section `## T…` of a file `specs/<feature>/records/*.md` or, for a generated task of versions 2 to 5, one entry of `specs/<feature>/tasks.md`. One task is one commit.

## Your workspace

The directory `leaf/` was made for this task. It holds:

- `lean-cas-dsl-leaves/`: this repository. You may push here and nowhere else.
- `lean-cas-dsl-leaf-contracts/`: read-only, the published interface: `api/`, the definition of the manifest `docs/claims.md`, the Python binding `python/`, the scenarios `tests/scenarios/` and `README.md`;
- `catalogue/`: read-only, one Markdown file per category with its operations, functors, laws and examples;
- `bin/cas-peer`: the program that checks manifests and runs scenarios.

You do not see the program that sends the requests, its tests, or the proofs behind the interface, and you do not need them. Everything that you must provide is stated in the interface. Where it is not, the interface has a defect: see "Contract defects".

## What you read

1. The record of the task, completely, and the `spec.md` of its feature.
2. For each operation, `api/obligations/<item id>.md`: the mathematical statement, the inputs, the complete result with its maps, the laws, the regions with an example of each, and the form of a request and of its answer. `api/wire-examples.md` shows complete messages.
3. `api/regions/<category>.txt`: the names of the regions and of the classes of maps that a claim may use; `api/routes/<category>.txt`: the pairs of parallel routes from the category.
4. The catalogue file of the category for the meaning and for examples, and `docs/engine-survey.md` for the native routines and their known errors.
5. The documentation and the source of the engine.

## What you write

- Handlers in `backends/<name>.py`. A handler decodes the arguments with the binding, calls the engine, and returns the complete result with every map that the result has, such as the projections of a product. Returned objects and maps can be used in later requests.
- Claims in the manifest files `leaves*.json` that the record names. A claim has the obligation, the region, the class of maps `arrows`, the evidence `dispatch` and the backend. It names no function. When a pair of parallel routes of the category has no published answer, one entry in the field `answers`: a published comparison, a preferred route, or two names.
- Tests in `tests/` with values from a source or from a calculation by hand, never from the output of your handler. A round trip through your own encoding shows nothing about a value.

Only the paths of the line `Paths:`.

## Rules

1. An answer on a claimed region is exact. There is no placeholder, no approximation, no empty value and no default.
2. A claim names the region on which the program works, and nothing larger. If it works on finite objects only, claim the finite region. If it does not compute the action on maps, set `arrows` to `none`.
3. Compute what is asked. An operation that the interface marks as derived is not leaf work, and a forgetful functor never is.
4. Use the routine of the engine if there is one. Check its hypotheses against the region that you claim, and do not rely on an order that its documentation does not promise.
5. A matrix is not a map between modules. It presents one after bases are chosen, and the bases come with the request. A basis is not a generating set: a module with torsion has generators and no basis.
6. Three failures are different. `malformed`: the message does not have the published form. `invalid`: the form is right and a hypothesis fails; name the evidence that the interface asks for. An engine that is absent or stops is an error of the environment, not an answer.
7. One backend does not import another one. If you need a value of another category, the interface has a request for it.
8. A request contains no history of an object. Do not ask for one, and do not keep a table of past calls.

## Commands

The table describes the tools as they are at the end of version 1. A command that does not exist yet in your checkout is the work of a later task; run the others.

Run them in `lean-cas-dsl-leaves/`, with `../bin` in the path.

| Command | Expected |
| --- | --- |
| `python3 ~/ai/spec-kit/workflows/roles.py check --role leaf --root ../..` | a line `role leaf: lean-cas-dsl-leaves ok (…)`, exit status 0 |
| `just setup` | exit status 0; prepares the interface at the revision in `contract.pin` |
| `just test-file backends/sage_sets.py tests/conformance/test_rankings.py::test_basic_scenarios` | `1 passed`; the first argument is the backend, the second one test |
| `cas-peer audit leaves.json` | one block for each published operation, claimed or not, with the state of each region: `covered`, `in-progress`, `open`, `undetermined` or `empty`; the last line begins with `summary: obligations` and ends with `doubly-covered 0` |
| `cas-peer run --manifest leaves.json ../lean-cas-dsl-leaf-contracts/tests/scenarios/laws` | exit status 0 when no scenario of a claimed region fails |
| `python3 scripts/check_leaf_rules.py --require-peer` | `leaf rules: <n> backends, <k> claims, <m> registrations, 0 findings` |
| `just conformance` | the last line ends with `mismatch 0` |
| `just test-commit` | exit status 0 within 60 seconds. `No result` means that the time ran out. It does not stop the commit, and it is not a pass. |
| `just test-push` | exit status 0, before the last commit of a part of a milestone |

Errors and warnings of these commands stop a commit and a push.

You do not commit by hand. Stage the paths, write the message where the workflow asks for it, and record the result with `speckit-flow advance`. The workflow commits, checks the box of the task and pushes after the last task of the milestone.

## Unfinished work

A leaf that covers a small region and says so is a correct leaf. The audit prints the rest as `open`, and that is information and not an error. There are three honest statements about a region on which you have no program:

- it is absent from the manifest: nobody works on it;
- it is listed under `inProgress` with the backend and a note: somebody works on it. No request is sent there;
- the section `extensions` of `api/obligations/<item id>.md` has a theorem that determines the values there from a region that you claim, and the manifest names this theorem under `extensions`. The audit prints the region as `covered` with the name of the theorem if everything that the theorem needs is claimed. You write no program for it. An extension that is not published cannot be used.

If the program lacks one constructor of a region, the claim is restricted by `forms`, and the audit prints the region as `open` with the forms.

There is no field that weakens a claim, and none that expresses confidence. A claim is true or it is an error. If a computation is right only for some objects of a region and no published region describes them, do not claim the region. Report the missing region as a contract defect.

The budget of the task is one number of hours. When it is used up and the next step is not the commit, hand the task back with the result `task_too_large`, the list of finished operations and the list of missing ones. It is then split. Finished operations may be committed with claims for exactly these.

You never see the statements that decide whether a leaf is trusted. If one fails, you receive this statement and correct the handler. If you cannot correct it at once, you remove the claim.

## Contract defects

The interface may be unclear or contradict itself, a region or a form for a value may be missing, or a scenario may contradict its obligation. Open one issue in `lean-cas-dsl-leaf-contracts` with the title `contract-defect: <item id>: <one line>` and four fields:

```text
Observed: the request, the answer and what is wrong or cannot be expressed
Expected by: the sentence of the interface or of the catalogue
Smallest example: one request or one line of a manifest
Proposed row or text: the correction that you propose
```

Then run `speckit-flow block` with the number of the issue. The clock of the task stops until the correction is published. Do not work around a defect, and do not look in other repositories for what was meant.

## Forbidden

- a change of `contract.pin`, which the integration role sets before your task;
- a path outside `Paths:`, and a change of an existing handler, claim or test that the record does not name;
- reading or asking for the source of the program that sends the requests, or for its tests;
- a claim larger than what works, or a region left out of the report because it fails;
- an answer that recognizes the input of a scenario or of a test;
- a test that is skipped, weakened or deleted, and `--no-verify`.
