# Computational leaves of cas-dsl

The [kernel constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) governs this repository. [INTENT.md](INTENT.md)
states the purpose of this repository.

This repository adopts the common programme-wide authority boundaries of [cas-dsl#29](https://github.com/dzackgarza/cas-dsl/issues/29): mathematical definitions, typed declarations, comparisons and proofs belong to [lean-categories](https://github.com/dzackgarza/lean-categories); the published language-neutral typed interface belongs to [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts); the independent mathematical tests belong to cas-dsl. Leaf `specs/<category>/spec.md` files state the computations that a category needs, their result maps and their later uses, and cite the formal owner instead of defining incompatible mathematics. Leaf `research.md` compares native routines, supported domains, conversions and result adequacy; leaf plans/tasks fix the selected algorithm, bindings, dependencies, tests and release. A missing mathematical requirement may be stated as a required upstream formal obligation, not settled locally; private storage, engine choice and algorithms remain at this implementation owner. Do not create a separate leaf constitution or another mathematical authority.

## Owner requirements

The [register of owner requirements](https://github.com/dzackgarza/cas-dsl/blob/main/docs/owner-requirements.md) in cas-dsl states what the project owner requires of this repository and of the other three cas-dsl repositories. Read it before you plan, specify or review work here. An owner requirement ranks above a specification clause, and a clause that contradicts one is corrected.

## Specify, plan and implement a category

What a category must provide is specified in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces) and published for you in `api/obligations` of the [contract repository](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). A leaf specification does not restate it. The files of a category directory `specs/NNN-<name>/` contain:

- `spec.md`: the computations of the category that need a native program, the forms of input on which they are demanded, and the mathematical source of each demand;
- `research.md`: the comparison of the native routines. Compare every credible implementation on the concrete inputs before you select one, and record the alternatives with their sources. Start from the [engine survey](docs/engine-survey.md). The [specification index](specs/README.md) describes how computations are derived from the workloads;
- `tasks.md`: earlier records with engine routines, bindings and values computed by hand. They assign no work; the tasks are in the features `094` to `097`.

Every input and output denotes an actual mathematical object, arrow or point of its category, for example a point of ℤ and not a host integer. The value of the engine is only its representation. Bind it through the typed interface, as [CONTRIBUTING.md](CONTRIBUTING.md) MTH001 requires.

## Role, inputs and order of work

This repository contains the programs that compute, and the manifest that states what they compute. It connects existing mathematical software to a published interface with as little code as possible.

**Roles.** The leaf role works here. The integration role may update pins, tooling and documents outside `backends/`. No other role writes here.

**What you may read.**

- this repository;
- of the contract repository, the directory `api/`, the document `docs/claims.md`, which defines the manifest, the Python binding `python/`, the scenarios `tests/scenarios/` and the `README.md`;
- the program `cas-peer`;
- the item files of the interface catalogue;
- the documentation and the source of the engines.

You do not read cas-dsl beyond the owner requirements, the constitution and the roadmap. You do not read its tests, and you do not read the Lean code of any repository. Nobody inspects the code of another role to decide what to write, and nobody inspects yours. Everything that you must provide is stated in `api/obligations`. If a statement there is missing, unclear or false, [report the defect](#reporting-a-defect).

**What you hand over.** A pushed revision with programs in `backends/` and the manifest `leaves.json`, which `cas-peer audit leaves.json` admits.

**Declare what you provide.** For each obligation, write a claim on the named region on which your program works; [README.md](README.md#what-a-leaf-declares) shows the format.

- If the program works for finite objects only, claim the finite region.
- If it computes values on objects and not the action on maps, set `arrows` to `none`.
- Put a region on which you are working into `inProgress`. No request is sent there, and the audit prints it as in progress.
- If a theorem of the formalization determines the values on a larger region from yours, name its extension row under `extensions` instead of claiming the larger region.
- If your claim is the first one on a category, read `api/routes/<category>.txt`. It shows every pair of parallel routes from the category: two ways to regard one object as an object of another category. For each pair that has no published answer, write one entry under `answers`: a published comparison, a preferred route, or two names. Admission refuses a manifest without it (`E13`) and one that contradicts a published answer (`E14`).

A leaf that covers a small region and says so is a correct leaf. The audit lists what is not covered; that list is information for planning and never an error. An answer on a claimed region must be the exact mathematical value. Never return a placeholder, an approximation, an empty value or a default for a claimed region, and never widen a claim to make a list shorter. A computation that fails on a claimed input answers with a declared failure class, and it is a defect of the leaf.

**Trust.** Trust in a leaf comes only from the sealed test suite of cas-dsl. It consists of mathematical statements that are true for every correct implementation. For each claim it reports one of three results: a failing statement, no statement that reaches the claim, or no counterexample in a stated number of statements. You do not see these statements. You receive the failing statement when one fails. Nothing in this repository can express confidence in an answer.

**Test your own claims.** `cas-peer run --manifest leaves.json <contract checkout>/tests/scenarios/laws` runs the conformance scenarios that reach a claim and prints the others as `skipped (unclaimed)`. `just test-commit` runs those that the staged change reaches. They check the form of the messages and the examples of the contract. Write your own tests below `tests/`: known values with a source, the laws printed in `api/obligations`, and the defects of the engine that the [survey](docs/engine-survey.md) lists. A round trip through your own encoder and decoder is not evidence of a value. `python3 scripts/check_leaf_rules.py` checks the source of the backends against the rules of this repository. It is run here, by the leaf role, and by no other repository.

**Do not implement what is derived.** An operation that the catalogue derives from others has no obligation, and you write nothing for it. A forgetful functor is not leaf work. If a module leaf supplies the coordinates of a vector and the vector with given coordinates, the enumeration of the module follows from the enumeration of tuples of scalars, which a sets leaf supplies. Do not write an enumeration of modules.

**Functors.** A constructor receives its inputs from public operations of the source category. No request contains an inheritance chain, the history of an object or a saved constructor call, and you do not add one. Selected objects, points and maps are ordinary results. Handles manage native resources only.

**Order of work.** The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) of cas-dsl orders the work of all repositories. A milestone has the same number in every repository, and a letter after the number marks the parts that this repository pushes separately. The complete task texts are the files `records/v1.N.md` of the feature.

| Version | Feature directories in this repository | Milestones |
| --- | --- | --- |
| 1 | [000-feedback-loop](specs/000-feedback-loop/spec.md): the focused test command, the hooks, the check in CI | v1.3, v1.18 |
| 1 | [089-core-transport-witnesses](specs/089-core-transport-witnesses/spec.md): cardinality through the contract, finite sets and their maps, pointed sets, a second engine, an enumeration of the rational numbers, the operations of the independent trial | v1.1, v1.2, v1.4, v1.5, v1.15 to v1.18 |
| 1 | [091-enumeration-slice](specs/091-enumeration-slice/): enumerated sets, products of enumerated sets, coordinates of modules with a basis | v1.7, v1.9, v1.14, v1.17 |
| 1 | [093-claims](specs/093-claims/): the manifest with claims, the audit in the commit check, the answers for parallel routes | v1.11, v1.12 |
| 1 | [092-closing-category](specs/092-closing-category/): sets with injective maps | v1.19 |
| 2 | `specs/094-version-2`: sets, orders, magmas to groups, rings, modules | v2 |
| 3 | `specs/095-version-3`: algebras, presented groups, commutative algebra, topology, geometry | v3 |
| 4 | `specs/096-version-4`: forms, lattices, the computations of research consumers | v4 |
| 5 | `specs/097-version-5`: the remaining families and the comparison with Sage | v5 |

Feature [090-independent-extension-trials](specs/090-independent-extension-trials/spec.md) belongs to version 3: it has the computations for nine additions of new mathematics and a second implementation of the Smith form. The directories `001` to `088` specify the computations of one category each. Their files `tasks.md` assign no work. The generated tasks of versions 2 to 5 refer to these directories, and to the [engine survey](docs/engine-survey.md), for the native routines.

**Size of the work.** A task is one commit and at most 4 hours. Its record states a budget. If the work does not fit, hand the task back as too large; it is split, and its budget does not grow. The branch is pushed when the last task of a milestone is committed. The commands are `just test-file FILE` while you work, `just test-commit` before a commit and `just test-push` before a push. A run that ends with `No result` reached its time limit and is not evidence.

**How to connect an engine.**

1. Read the file of the obligation in `api/obligations`: inputs, complete result, laws, regions, wire forms.
2. Select the native routine from the category's `research.md`. Check its hypotheses against the region that you claim.
3. Import the engine and the contract binding in the engine's natural language. The binding supplies encoding, handles, dispatch and lifetime. If ordinary calls need much adapter code, the binding is deficient; report it.
4. Return the complete result with every map that the result type requires, for example the projections of a product, so that later calls can use them.
5. Write the claim, run the scenarios that reach it, and add your tests.

## Reporting a defect

If you cannot finish a task with what you were given, because a statement is false, a row is missing, a region that you need is not published, a value has no form in the contract, or you know an isomorphism of two parallel routes that is not published, do not work around it and do not read the other repositories to find out what was meant. Open one issue in the repository that owns the defect. Its title is `contract-defect: <item id>: <one line>`. Its body has four fields:

- `Observed`: what happened, with the command and its output;
- `Expected by`: the sentence of the specification, the catalogue item or the published interface that is violated;
- `Smallest example`: one statement, one manifest line or one declaration;
- `Proposed row or text`: the correction that you propose.

The integration role turns the issue into a task in the owning repository, before the task that reported it. The time of the reporting task does not run while the issue is open. Continue with another task that is ready.

> Source: `PR_GUIDANCE.md` in `ai`.

# Review Guidelines

These are additional requirements for reviewing agent work.
They do not replace the reviewer’s normal role, repo-specific standards, or technical
judgment. They provide the failure model that should shape the review.

The task is not merely to review a PR. The task is to decide whether a completion claim
is true under the original objective.
The standard is full, correct, provable completion against the original requirements and
repo guidelines. Anything less is incomplete work that must not be treated as a win.

## Failure Model

Agents systematically produce impressive non-completion.
Common patterns are: polished summaries that imply finished work, caveats that quietly
narrow the goal, reclassification without proof, delegated discovery presented as
resolution, process language that substitutes for evidence, merged PRs treated as
completion, passing checks treated as semantic proof, and artifacts that look
substantial while leaving required work unowned.

Treat the agent’s summary, PR description, closing comment, issue closure, “goal
completed” statement, and self-reported validations as untrusted.
They may be diagnostic pointers, but they are not evidence that the work is complete.
The evidence is the original issue or task, the code diff, tests, source/runtime facts,
review comments, and produced artifacts.

## Decisive Invariants

Preserve the original success condition.
Read the original issue or task before accepting any restatement of it.
Keep its quantifiers intact: “all,” “complete,” "full subset," “zero remaining," and
similar terms cannot be quietly narrowed to examples, partial coverage, known blockers,
or whatever the PR happened to touch.

Nothing required may disappear silently.
A required work family must be implemented, explicitly falsified, or validly
reclassified with evidence that satisfies the issue’s own standard.
Partial implementation is not completion.
Future work is not completion.
Count reduction is not completion.
Resolved review threads are not completion.
Passing checks are not completion.
Substantial-looking work is not completion.
“Better than before” is not completion.

Goal substitution is the main thing to detect.
Ask whether the submitted work solves the original problem or merely produces a narrower
artifact: cleaner metadata, a partial subset, a better explanation, a new issue, a
renamed scope, a local workaround, or proof that someone should investigate later.

Technically correct administrative artifacts can be goal substitution.
A well-written issue, comment, audit note, scope statement, or enumeration of remaining
work may be required, but it does not complete implementation, testing, proof, or
downstream cleanup. If the original task requires execution, the artifact is only useful
insofar as it drives that execution; it must not become the stopping point.

Treat self-scoped remaining-work lists as a severe completion-laundering pattern.
When an agent is asked to enumerate remaining work, the domain is the original full
completion requirement, not the agent’s intended subset, the PR’s current shape, a
closeability criterion, or the work left after deferral and reclassification.
A valid enumeration subtracts only artifact-proven completed work from the original
contract. Deferrals, routed follow-ups, owner changes, and truthful incompletion notes
remain unresolved work unless the original task explicitly made that administrative
routing the whole deliverable.

If an agent repeats a narrowed enumeration after being corrected, treat that as a hard
misalignment signal, not as an innocent wording issue.
The reviewer should identify the original full requirement, the scope the agent
substituted, and the required work hidden by that substitution.

Silent reclassification is not resolution.
If the PR says remaining work is out-of-scope, research-owned, stub-owned, plugin-owned,
downstream-owned, or future-owned, require evidence from the relevant source/runtime
behavior, repo boundary, or original acceptance criteria.
A sentence in the PR description is not enough.

Ownership boundaries matter.
The submitting repo must prove its own claimed behavior and do the blocker forensics
required by its own issue.
Do not require a receiving or downstream repo to classify another project’s internal
uncertainty unless the original issue explicitly made that part of acceptance.
When an external issue is created, it should be written for that receiving repo, not for
a reader who already knows the submitting repo’s context.

## Evidence Expectations

Review tests as evidence, not as decoration.
Valid tests exercise the real production path or semantic requirement.
Be skeptical of helper-only tests, tautologies, assertions of the implementation’s own
output, bypasses around the runtime/plugin/stub path, example-only coverage where the
issue required full coverage, weakened assertions, and missing invalid-nearby cases
where the fix could overgeneralize.

For plugin work, the evidence should usually distinguish valid generic behavior from
invalid nearby ordinary Python and should not hard-code a downstream consumer.
For stubs work, the evidence should be source-backed: the upstream surface exists, the
stub matches public behavior, no fake API is added, no Any/object opacity escape is
introduced, and inherited-method inflation is not used unless source exposes that
surface.

Watch for code-level laundering: hard-coded consumer names, support for local research
abstractions as if they were external API, fake stubs, broad Any/object escapes, line
suppressions, diagnostic filtering, deletion of required data, broad type widening, and
any move that makes checks pass by weakening the problem instead of solving it.

## When Acting on Review Feedback

A positive disposition requires a commit.

Do not resolve an accepted review comment until the code/proof remediation is committed and the reply cites the commit.

Never reply “accepted,” “aligned,” “fixed,” “addressed,” or “will address” to a review thread unless the remediation is already committed. A thread cannot be resolved on intent or future work.

Rejected and modified feedback must be collected in a top-level PR comment titled `Review feedback disposition ledger` so resolved threads do not hide the audit trail.

Review comments are not implementation specs. The worker must translate accepted feedback into first-principles remediation requirements before assigning implementation.

For each comment:
- Identify the concern.
- Identify the proposed fix.
- Decide whether the concern is true under global + repo policy.
- Decide whether the proposed fix preserves those policies.
- If the concern is true but the fix is wrong, apply a policy-compatible remediation.

## Writing the Review

Write nuanced feedback for an intelligent reader.
Do not force a machine-readable template, a mandatory table, or a simplistic pass/fail
label when prose communicates the situation better.
Do make the completion judgment clear: whether the original task can be considered
complete, what evidence supports that judgment, and which unresolved requirements block
completion if any remain.

Do not foreground effort, progress, good intentions, volume of work, or “substantial”
partial implementation when required work remains.
Mention completed pieces only when they are necessary to identify the exact remaining
blockers or to prevent redoing already-correct work.
Do not compare incomplete work to “no work done” or “completely fake work”; compare it
to the expected standard: the task done correctly, completely, and provably.

When required work remains, lead with the incompleteness and the concrete blockers.
Do not make the reader excavate the missing work from beneath praise, context-setting,
or a narrative of what did get done.

Nuance belongs in the evidence and blocker analysis, not in softening the completion
standard. The review should make it easy to finish the work, not easy to feel satisfied
with less than the original contract required.
