# Findings from analysis 0 of run 6fe98d13

| ID | Source | Location | Finding | Outcome | Consequence | Class | Correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | R79 | Open tasks after 089 T009 | 44 later version-one units lack measured token limits. | T009 has its own measured limit. | No change to T009. | Debt | Before assignment each feature planner must use comparable completed work and link its measurements in the owning record. |
| E2 | SC-001 and scenario coverage | 089 and 091 plan.json | T009 now names SC-001. Later scenario checks still lack some requirement links. | Their executable checks are present. | No change to those checks. | Debt | Link the remaining requirements to their actual consumers in each feature's next revision. |
| F5 | Execution order check | 090 T004 and 094 T610, T20001 | External gates precede these versions but local provider edges are missing. | Neither version can start now. | No version-one change. | Debt | Check the preparation, manifest and release prerequisites in the owning version before opening it. |
