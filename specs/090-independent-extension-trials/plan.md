# Plan: computations for nine additions and a second Smith form

| Task | Role | Result | Budget |
| --- | --- | --- | --- |
| T004 | integration | `contract.pin` names the contract revision with the nine additions | 0.5h |
| T001 | leaf | `backends/sage_additions.py` with the claims of the new primitive operations | 4h |
| T002 | leaf | `backends/gap_smith.py`, a second Smith form | 3h |
| T003 | integration | the four manifests of the exchange, all scenarios, the published revision | 2h |

T001 and T002 have different authors and do not depend on each other. The receipt at T004 checks the held cas-dsl 003 commit at T374, including T181 and T373 for the nine additions and T374 for the exchange. There is one push, after T003. The complete texts are in [records/V3-BASE.md](records/V3-BASE.md); [research.md](research.md) compares the systems that can compute the operations.

## Choices already made

- The new operations are served by one new program on Sage, because groups, rings and finite sets of the additions exist in Sage and the reader of descriptions in `backends/wire.py` is shared.
- The second Smith form uses GAP, `SmithNormalFormIntegerMatTransforms`, because the first program uses Sage's `smith_form`. The two systems choose different transformations, so a consumer that relies on particular transformations is found.
- Lists of homomorphisms and of quandle maps are found by a search over the images of generators. The claims name the finite region; the size that a search can handle is a bound of time and not of the claim.

## Failure

If an obligation page does not determine an answer, the author reports a contract defect and stops. If an old file would have to change, the baseline was not general enough; the finding goes to cas-dsl 003 T177, which describes the repair.
