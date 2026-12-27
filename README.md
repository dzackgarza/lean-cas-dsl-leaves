# Computational leaves of cas-dsl

## Place in the ecosystem

This repository contains the programs that compute for [cas-dsl](https://github.com/dzackgarza/cas-dsl), a mathematical language in which one writes definitions and statements about objects of categories. The programs connect SageMath, GAP and other existing software to the published interface of [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). The mathematics, which means definitions, hypotheses and proofs, is owned by [lean-categories](https://github.com/dzackgarza/lean-categories).

- **What a leaf is:** a backend program together with claims. A claim names one operation and the part of its category on which the program answers. One program may serve several categories, and several programs may serve one category.
- **Who works here:** the leaf role. The integration role updates pins and tooling.
- **What it reads:** the directory `api/`, the document `docs/claims.md`, the Python binding and the scenarios of the contract repository, the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces), and the engines. It does not read the code of the other repositories.
- **What crosses the contract:** the manifest `leaves.json`; typed requests; typed answers with every map that the result requires; failures; handles for native values. A leaf sends no proof and no statement of confidence.
- **Who relies on it:** cas-dsl uses a pinned revision of this repository. It reads the manifest and exchanges messages with the programs. It does not read their code.

Trust in a leaf comes only from the sealed test suite of cas-dsl, which consists of mathematical statements that hold for every correct implementation. The tests and scenarios here find mistakes early; they do not establish trust.

## What a leaf declares

`leaves.json` (format version 3) lists claims:

```json
{
  "version": 3,
  "backends": [
    { "name": "sage-sets", "command": "python3", "args": ["backends/sage_sets.py"] }
  ],
  "claims": [
    { "obligation": "046.nth",
      "on": { "host": "cat.enumeration_preserving_sets", "inside": ["clf.enumeration_preserving_sets.finite"] },
      "arrows": "none", "dispatch": "byForm",
      "backend": "sage-sets" }
  ],
  "inProgress": [
    { "obligation": "046.nth",
      "on": { "host": "cat.enumeration_preserving_sets", "inside": ["clf.enumeration_preserving_sets.infinite"] },
      "backend": "sage-sets", "note": "diagonal traversal not written" }
  ],
  "extensions": [],
  "routes": [],
  "answers": [],
  "registrations": []
}
```

| Field | Meaning |
| --- | --- |
| `obligation` | the identifier of the operation in the interface catalogue; `046.nth` is the element at a given position of an enumerated set |
| `on` | the source category, and the regions in whose intersection the claim holds. An empty list `inside` claims the whole category. The optional list `forms` restricts the claim to constructor forms |
| `arrows` | `none`, or the name of a published class of maps of the category, such as `isos` or `all`: the maps on which the claim includes the action |
| `dispatch` | how one knows that an object lies in the region: from its constructor (`byForm`), from data that it carries (`carried`), or by another claimed decision (`decided`) |
| `backend` | the program that answers, an entry of `backends` |
| `inProgress` | regions on which the author works; no request is sent there |
| `extensions` | registered theorems by which a claim on a smaller region determines the values on a larger one |
| `routes` | which program is used where the claims of two programs overlap |
| `answers` | for a pair of parallel routes without a published answer: how an expression that needs one of them is read |
| `registrations` | operations that are published as requests and belong to no obligation |

With the manifest above, the program returns the element at a position of a finite enumerated set. `cas-peer audit leaves.json` prints:

```text
046.nth  transformation  on cat.enumeration_preserving_sets
  objects  finite    covered      sage-sets  byForm
  objects  infinite  in-progress  sage-sets  note: diagonal traversal not written; witness RankedIntegers()
  residual: infinite
```

A request for the element of ℤⁿ at a position, for n ≥ 1, falls into the same gap: the set ℤⁿ is infinite, and its enumeration is that of tuples of integers, carried along the coordinates. The corresponding request for (ℤ/5)ⁿ is served as soon as some module program claims the coordinates. A module program never claims an enumeration.

The reference for the format is [claims.md](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/docs/claims.md) of the contract repository. All eight fields are present, also when they are empty. Until milestone v1.11 the file has format version 2, which has the fields `backends` and `registrations` only. That format is still admitted. It makes no claims, so its audit shows no covered region.

`leaves.gap.json` and `leaves.mixed.json` have the same format. In the first GAP computes the finite and pointed sets, and in the second they are shared between Sage and GAP.

## Adding a leaf

1. Choose an existing implementation of the operations that you want to provide. The [engine survey](docs/engine-survey.md) and the `research.md` of the [category](specs/README.md) compare them.
2. Write a program below `backends/` that imports the engine and the contract binding, and connect each operation to the engine call. Use the binding for data conversion, invocation and lifetime. Keep native objects and returned maps available for later calls.
3. State your claims in [leaves.json](leaves.json), on the regions where the program works, and list the regions in progress. For the first claim on a category answer its open pairs of parallel routes, which `api/routes/<category>.txt` of the contract repository lists.
4. Run `cas-peer audit leaves.json`, then `cas-peer run --manifest leaves.json <contract checkout>/tests/scenarios/laws`, which runs the scenarios of the claimed regions, and your own tests in `tests/`.

The public interface does not depend on the language of the program. If the interface does not let you express a correct answer, report the defect as described in [AGENTS.md](AGENTS.md#reporting-a-defect).

## Check a change

Run `just test-file tests/test_manifest_gate.py test_commit_checks_the_staged_manifest`
to check how Git handles a staged manifest. Omit the case to run that file.
This uses the prepared Python environment of [ai-review-ci](https://github.com/dzackgarza/ai-review-ci),
which owns the focused runner, Git hooks and Python CI profile.
The [justfile](justfile) adds the leaf boundary check to those gates.
The [transport plan](specs/089-core-transport-witnesses/plan.md) owns backend packaging and conformance.

## Version plan

The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) of cas-dsl orders the work of all repositories. The features of this repository take part in it as follows.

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

A category has no computational version that a leaf must complete. Each operation of the catalogue belongs to a milestone, and a leaf covers a region of it by a claim.

## Further documents

- [AGENTS.md](AGENTS.md): the procedure for the leaf role.
- [ARCHITECTURE.md](ARCHITECTURE.md): the subsystems, the manifest, and a map of the source.
- [CONTRIBUTING.md](CONTRIBUTING.md): the policies of the repository.
- [specs/README.md](specs/README.md): the index of the category specifications.
- The [constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) and the [owner requirements](https://github.com/dzackgarza/cas-dsl/blob/main/docs/owner-requirements.md) govern all four repositories.
