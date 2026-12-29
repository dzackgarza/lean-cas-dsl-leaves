# Plan: claims of the Sage backends

## Summary

The programs first learn the objects that are still missing in the regions which they are going to claim. Then the manifest is rewritten in one commit that changes no program. The operation of a magma, the module of an algebra and the answer for its two readings follow with the milestone in which their requests are published.

## Technical context

- Python 3 of Sage in the research image; `python3` elsewhere for scripts that need no engine.
- The contract revision of `contract.pin`, checked out in `.cache/contract/<revision>`. It provides `cas_port`, `cas_value`, the scenarios, and the file `api/declared-ports.json`, whose key `obligations` gives the operations of each obligation.
- The program `cas-peer`, built from the same contract revision and present in the search path of the working area of the leaf role.

## Rules of CONTRIBUTING.md

| Rule | How it is met |
| --- | --- |
| Leaves are separate | `sage-modules` and `sage-rings` receive residues as values of the contract and do not import `sage_sets.py`. |
| Only declared operations | The rule check reads the operations of a claim from the contract export. |
| Handlers and registrations agree | A handler belongs to a registration or to an operation of a claimed obligation of its backend. |
| No reference to a consumer | Texts and code speak of a client and its request. |
| Values only in contract form | `cas_value` writes every reply. |

## Decisions

- **The missing objects come before the claims.** The claim for finite enumerated sets includes the residues and every power of them, and a restriction by `forms` looks only at the outermost constructor. A claim written first would have been false for the power of the residues.
- **Coordinates over a general ring are a permutation.** Both published bases of Rⁿ are permutations of the standard one. The coordinates of a vector are its components in another order. Sage's modules with a basis need a principal ideal domain, which ℤ/6 is not.
- **Finite and infinite enumerated sets have separate claims**, so that a report about failures distinguishes them.
- **The infinite sets of `002.cardinality` are claimed by their forms.** A set of real numbers is infinite too, and its cardinality is not a value of the reply.
- **The module of an algebra is the module over the base ring.** The programs of this repository serve bases and coordinates over the base ring. The module over the algebra itself is reached by its name.
- **The old manifest is kept as test data.** The tests of the rule about owners edit registrations.

## Order

v1.11b: T004 pins the contract, then T001 and T002 establish the region claims after the statements of cas-dsl are sealed. v1.12b: T005 pins the parallel-functor contract, then T006 and T003 implement and answer its requests after the statements of cas-dsl are sealed. Each section publishes after its complete behavior passes acceptance. No other task changes `contract.pin`.
