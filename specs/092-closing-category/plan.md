# Plan: computations for sets with injective maps

| Task | Role | Result | Budget |
| --- | --- | --- | --- |
| T002 | integration | `docs/roles/leaf.md`, checked against the finished tools | 1h |
| T003 | integration | the contract revision with the category | 0.5h |
| T001 | leaf | handlers, claims and tests of the four requests | 4h |

T002 comes first, because the document is what the author of T001 reads. T003 waits for lean-cas-dsl-leaf-contracts 005 T001 and is the only task that changes the pin. T001 also waits for cas-dsl 001 T356: the statements that judge the result are fixed before the work begins, and its author does not see them. There is one push, after T001. The complete texts are in [records/v1.19.md](records/v1.19.md).

## Choices already made

- The program is `backends/sage_sets.py`, which already serves the enumerated sets. The new operations use finite sets and maps only, and a program of its own would repeat its start and its decoding.
- Subsets come from Sage's `Subsets(range(n), k)`, sorted lexicographically by their increasing lists. The order that Sage returns is not relied on.
- Injectivity is decided from the list of values with a dictionary from value to first position. This gives the two positions of the refusal at once. Sage's `FiniteSetMaps` has no such answer.
- The claims have `dispatch: "byForm"`, because the interface has a fact for each form of a finite set.

## Failure

If the published interface does not say what to compute or how to write it, the author reports a contract defect and stops. If the work does not fit into the budget, the task is handed back and split by request. The closing audit then has the result that its report states.
