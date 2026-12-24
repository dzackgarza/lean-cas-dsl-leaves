# Tasks for [Version 2: native implementations of the ordinary categories: sets, orders, groups, rings, modules](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/18)

The tasks below are the authority for the work of this feature. The first list was produced by `scripts/plan_versions.py` of cas-dsl from the category catalogue and from the records in [records/](records/). Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v2.16: The backends answer by the maintained message transport
Deliverable: every backend of `leaves.json` answers the conformance cases through JSON-RPC messages, with no change in a file below `backends/`.
Inspect: run `just conformance`; it prints the same lines as before this milestone.
Acceptance: just test-ci

### Unit 1: T610
Paths: contract.pin, tests/conformance/**, tests/leaf_process.py, tests/test_transport.py, README.md, CONTRIBUTING.md
Budget: 3h
- [ ] T610 id = "T610"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T612"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Move the backends and their test clients to cas-computation/4. Role: integration. Agent: weaker. Proves: the actual leaves use the published transport. Full text: [records/V2-M00.md](records/V2-M00.md), section T610."
    acceptance = "- `just conformance` prints the same lines as at the previous commit and exits 0.\n- `git diff --name-only HEAD~1 -- backends | wc -l` prints `0`.\n- `cas-peer audit leaves.json` exits 0.\n- `just test-commit` exits 0."

## Milestone v2.30: Sets (1 of 6)
Deliverable: programs with claims for 14 obligations of `001-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.naturals`; it asks the program for the example (with X=ℕ, x=1, g(k)=2k, u(10)=1024) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 2: T20001
Paths: contract.pin
Budget: 0.25h
- [ ] T20001 id = "T20001"
    order = 1
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20003"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.30. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.30. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 3: T20002
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20002 id = "T20002"
    order = 2
    prerequisites = ["T20001", "dzackgarza/cas-dsl#30:T20002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 1 of 4. Role: leaf. Items: `001.naturals` (Sage: NonNegativeIntegers), `001.number-sets` (SymPy: Integers Rationals Reals Complexes), `001.equal-elements` (CAP: IsEqualForElementsOfFinSets), `001.is-surjective` (Sage: is_surjective). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/sympy_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 4: T20003
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20003 id = "T20003"
    order = 3
    prerequisites = ["T20001", "dzackgarza/cas-dsl#30:T20003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 2 of 4. Role: leaf. Items: `001.initial` (CAP: InitialObject UniversalMorphismFromInitialObject), `001.equalizer` (CAP: Equalizer EmbeddingOfEqualizer UniversalMorphismIntoEqualizer), `001.pullback` (CAP: DirectProduct Equalizer (composed)), `001.is-injective` (Sage: is_injective). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 5: T20004
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20004 id = "T20004"
    order = 4
    prerequisites = ["T20001", "dzackgarza/cas-dsl#30:T20003", "dzackgarza/cas-dsl#30:T20004"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 3 of 4. Role: leaf. Items: `001.inverse` (GAP: InverseGeneralMapping RestrictedInverseGeneralMapping), `001.section` (Sage: section), `001.limit` (CAP: Limit ProjectionInFactorOfLimit UniversalMorphismIntoLimit), `001.hom-set` (Sage: FiniteSetMaps cardinality). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 6: T20005
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
- [ ] T20005 id = "T20005"
    order = 5
    prerequisites = ["T20001", "dzackgarza/cas-dsl#30:T20004", "dzackgarza/cas-dsl#30:T20005"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 4 of 4. Role: leaf. Items: `001.image` (Sage: image_set), `001.factor-through-mono` (CAP: Lift IsLiftable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.31: Sets (2 of 6); Quotients of sets (1 of 3)
Deliverable: programs with claims for 15 obligations of `001-sets` and `073-quotients-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.subobject-classifier`; it asks the program for the example (χ of the even integers sends 3 to false) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 7: T20006
Paths: contract.pin
Budget: 0.25h
- [ ] T20006 id = "T20006"
    order = 6
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20007"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.31. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.31. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 8: T20007
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20007 id = "T20007"
    order = 7
    prerequisites = ["T20006", "dzackgarza/cas-dsl#30:T20008"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 1 of 4. Role: leaf. Items: `001.subobject-classifier` (CAP: SubobjectClassifier ClassifyingMorphismOfSubobject), `001.powerset` (Sage: Subsets), `001.powerset-preimage` (CAP: Preimage), `001.image-preimage-adjunction` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py`, `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 9: T20008
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20008 id = "T20008"
    order = 8
    prerequisites = ["T20006", "dzackgarza/cas-dsl#30:T20008", "dzackgarza/cas-dsl#30:T20009"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 2 of 4. Role: leaf. Items: `001.quotient` (Sage: DisjointSet), `001.quotient-map` (CAP: UniversalMorphismFromCoequalizer (does not check it)), `001.singleton` (own algorithm), `001.finite-subsets` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/gap_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 10: T20009
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
- [ ] T20009 id = "T20009"
    order = 9
    prerequisites = ["T20006", "dzackgarza/cas-dsl#30:T20009", "dzackgarza/cas-dsl#30:T20010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 3 of 4. Role: leaf. Items: `001.multisets` (Sage: OrderedMultisetPartitionsIntoSets (related)), `001.lists` (Sage: FiniteWords), `001.evaluate-at-points` (own algorithm), `001.generated-subset` (Sage: RecursivelyEnumeratedSet graded_component breadth_first_search_iterator). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 11: T20010
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
- [ ] T20010 id = "T20010"
    order = 10
    prerequisites = ["T20006", "dzackgarza/cas-dsl#30:T20011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets), part 4 of 4. Role: leaf. Items: `001.approximate-real` (own algorithm), `001.mono-epi-factorisation` (CAP: Lift). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 12: T20011
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 0.75h
- [ ] T20011 id = "T20011"
    order = 11
    prerequisites = ["T20006", "dzackgarza/cas-dsl#30:T20012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quotients of sets (073-quotients-sets). Role: leaf. Items: `073.generated-equivalence` (Sage: union). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.32: Sets (3 of 6); Arrows of sets (1 of 3); Categories (1 of 5)
Deliverable: programs with claims for 8 obligations of `001-sets`, `041-arrows-sets` and `categories`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.coequalizer`; it asks the program for the example (for f,g:{a}→[3] with f(a)=0, g(a)=2 the quotient has 2 elements) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 13: T20012
Paths: contract.pin
Budget: 0.25h
- [ ] T20012 id = "T20012"
    order = 12
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20011"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.32. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.32. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 14: T20013
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
- [ ] T20013 id = "T20013"
    order = 13
    prerequisites = ["T20012", "dzackgarza/cas-dsl#30:T20015"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets (001-sets). Role: leaf. Items: `001.coequalizer` (CAP: Coequalizer ProjectionOntoCoequalizer UniversalMorphismFromCoequalizer), `001.colimit` (CAP: Colimit InjectionOfCofactorOfColimit UniversalMorphismFromColimit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 15: T20014
Paths: backends/*_arrows_sets.py, leaves.json, audits/041-arrows-sets.txt, tests/**
Budget: 3h
- [ ] T20014 id = "T20014"
    order = 14
    prerequisites = ["T20012", "dzackgarza/cas-dsl#30:T20016", "dzackgarza/cas-dsl#30:T20017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Arrows of sets (041-arrows-sets). Role: leaf. Items: `041.arrow` (CAP: MapOfFinSets), `041.square` (Catlab: as spans), `041.arrow-map` (own algorithm), `041.element-family` (Sage: Family FiniteFamily LazyFamily TrivialFamily). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [041-arrows-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/041-arrows-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_arrows_sets.py`, `backends/catlab_arrows_sets.py`, `backends/python_arrows_sets.py` and `backends/sage_arrows_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/041-arrows-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/041-arrows-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 16: T20015
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 1.5h
- [ ] T20015 id = "T20015"
    order = 15
    prerequisites = ["T20012", "dzackgarza/cas-dsl#30:T20018"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Categories (categories). Role: leaf. Items: `categories.category` (CAP: CreateCapCategory CapCategory), `categories.functor` (Sage: Functor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/gap_categories.py` and `backends/sage_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.34: Cardinals (1 of 3); Core of sets (1 of 4)
Deliverable: programs with claims for 11 obligations of `003-cardinals` and `002-core-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/003.power`; it asks the program for the example (2^3=8 and (2^ℵ₀)^ℵ₀=2^ℵ₀) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 17: T20016
Paths: contract.pin
Budget: 0.25h
- [ ] T20016 id = "T20016"
    order = 16
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20014"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.34. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.34. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 18: T20017
Paths: backends/*_cardinals.py, leaves.json, audits/003-cardinals.txt, tests/**
Budget: 3h
- [ ] T20017 id = "T20017"
    order = 17
    prerequisites = ["T20016", "dzackgarza/cas-dsl#30:T20021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Cardinals (003-cardinals), part 1 of 2. Role: leaf. Items: `003.cardinal` (own algorithm), `003.sum` (own algorithm), `003.product` (Sage: cardinality), `003.power` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [003-cardinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/003-cardinals.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinals.py` and `backends/sage_cardinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/003-cardinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/003-cardinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 19: T20018
Paths: backends/*_cardinals.py, leaves.json, audits/003-cardinals.txt, tests/**
Budget: 3h
- [ ] T20018 id = "T20018"
    order = 18
    prerequisites = ["T20016", "dzackgarza/cas-dsl#30:T20021", "dzackgarza/cas-dsl#30:T20022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Cardinals (003-cardinals), part 2 of 2. Role: leaf. Items: `003.to-natural` (own algorithm), `003.beth` (own algorithm), `003.equality` (own algorithm), `003.aleph` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [003-cardinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/003-cardinals.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/003-cardinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/003-cardinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 20: T20019
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 2.25h
- [ ] T20019 id = "T20019"
    order = 19
    prerequisites = ["T20016", "dzackgarza/cas-dsl#30:T20023"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of sets (002-core-sets). Role: leaf. Items: `002.iso` (Sage: FiniteSetMap_MN), `002.compose` (GAP: CompositionMapping InverseGeneralMapping), `002.iso-set` (Sage: FiniteSetMaps all maps, bijections by filter). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py` and `backends/gap_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.35: Finite sets (1 of 4); Sets (4 of 6); Preordered sets (1 of 3); and 1 more category
Deliverable: programs with claims for 6 obligations of `005-finite-sets`, `preorders` and `008-partial-orders`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/005.from-enumerated`; it asks the program for the example (((a,b),2) and ((b,a),2) both map to {a,b}) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 21: T20020
Paths: contract.pin
Budget: 0.25h
- [ ] T20020 id = "T20020"
    order = 20
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20018"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.35. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.35. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 22: T20021
Paths: backends/*_finite_sets.py, leaves.json, audits/005-finite-sets.txt, tests/**
Budget: 3h
- [ ] T20021 id = "T20021"
    order = 21
    prerequisites = ["T20020", "dzackgarza/cas-dsl#30:T20027", "dzackgarza/cas-dsl#30:T20028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finite sets (005-finite-sets). Role: leaf. Items: `005.from-enumerated` (own algorithm), `005.finite-limits` (CAP: DirectProduct Equalizer), `005.finite-colimits` (CAP: Coproduct Coequalizer), `005.function-sets` (Sage: FiniteSetMaps). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [005-finite-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/005-finite-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_sets.py`, `backends/gap_finite_sets.py` and `backends/sage_finite_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/005-finite-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/005-finite-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 23: T20022
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 0.75h
- [ ] T20022 id = "T20022"
    order = 22
    prerequisites = ["T20020", "dzackgarza/cas-dsl#30:T20030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Preordered sets (preorders). Role: leaf. Items: `preorders.preorder` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 24: T20023
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 0.75h
- [ ] T20023 id = "T20023"
    order = 23
    prerequisites = ["T20020", "dzackgarza/cas-dsl#30:T20031"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders). Role: leaf. Items: `008.poset` (Sage: Poset with an element list and a comparison function). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.36: Subobjects of sets (1 of 4)
Deliverable: programs with claims for 15 obligations of `006-subobjects-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/006.from-mono`; it asks the program for the example ({0,2}→[3] is a subobject with extent of 2 points) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 25: T20024
Paths: contract.pin
Budget: 0.25h
- [ ] T20024 id = "T20024"
    order = 24
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20021"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.36. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.36. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 26: T20025
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
- [ ] T20025 id = "T20025"
    order = 25
    prerequisites = ["T20024", "dzackgarza/cas-dsl#30:T20034"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets), part 1 of 4. Role: leaf. Items: `006.from-mono` (Sage: ImageSubobject), `006.morphism` (CAP: LiftAlongMonomorphism), `006.domain` (Sage: lift), `006.inclusion-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py`, `backends/gap_subobjects_sets.py` and `backends/python_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 27: T20026
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
- [ ] T20026 id = "T20026"
    order = 26
    prerequisites = ["T20024", "dzackgarza/cas-dsl#30:T20034", "dzackgarza/cas-dsl#30:T20035"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets), part 2 of 4. Role: leaf. Items: `006.inclusion-to-arrows` (own algorithm), `006.empty` (own algorithm), `006.from-predicate` (Sage: ConditionSet), `006.mono-over` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_sets.py` and `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 28: T20027
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
- [ ] T20027 id = "T20027"
    order = 27
    prerequisites = ["T20024", "dzackgarza/cas-dsl#30:T20035", "dzackgarza/cas-dsl#30:T20036"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets), part 3 of 4. Role: leaf. Items: `006.contains` (Sage: __contains__), `006.equal-subobjects` (GAP: IsEqualSet), `006.inclusion` (Sage: issubset issuperset), `006.selected-inclusions` (Sage: has_coerce_map_from). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py` and `backends/gap_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 29: T20028
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 2.25h
- [ ] T20028 id = "T20028"
    order = 28
    prerequisites = ["T20024", "dzackgarza/cas-dsl#30:T20036"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets), part 4 of 4. Role: leaf. Items: `006.meet` (Sage: intersection), `006.join` (Sage: union Set_object_union), `006.complement` (Sage: complement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.37: Subobjects of sets (2 of 4); Core of subobjects of sets (1 of 3); Subsets with a point predicate
Deliverable: programs with claims for 7 obligations of `006-subobjects-sets`, `042-core-subobjects-sets` and `043-subsets-point-predicates`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/006.preimage`; it asks the program for the example (f(n)=n² on ℤ: f^{-1}{1,4}={−2,−1,1,2}) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 30: T20029
Paths: contract.pin
Budget: 0.25h
- [ ] T20029 id = "T20029"
    order = 29
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20025"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.37. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.37. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 31: T20030
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 1.5h
- [ ] T20030 id = "T20030"
    order = 30
    prerequisites = ["T20029", "dzackgarza/cas-dsl#30:T20039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets). Role: leaf. Items: `006.preimage` (GAP: PreImagesSet), `006.direct-image` (Sage: ImageSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_subobjects_sets.py` and `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 32: T20031
Paths: backends/*_core_subobjects_sets.py, leaves.json, audits/042-core-subobjects-sets.txt, tests/**
Budget: 0.75h
- [ ] T20031 id = "T20031"
    order = 31
    prerequisites = ["T20029", "dzackgarza/cas-dsl#30:T20041"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of subobjects of sets (042-core-subobjects-sets). Role: leaf. Items: `042.iso` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [042-core-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/042-core-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/042-core-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/042-core-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 33: T20032
Paths: backends/*_subsets_point_predicates.py, leaves.json, audits/043-subsets-point-predicates.txt, tests/**
Budget: 3h
- [ ] T20032 id = "T20032"
    order = 32
    prerequisites = ["T20029", "dzackgarza/cas-dsl#30:T20043", "dzackgarza/cas-dsl#30:T20044"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subsets with a point predicate (043-subsets-point-predicates). Role: leaf. Items: `043.object` (own algorithm), `043.transport` (own algorithm), `043.boolean-operations` (SymPy: And Or Not), `043.point-lift` (CAP: LiftAlongMonomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [043-subsets-point-predicates](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/043-subsets-point-predicates.md) names the domain and the method. Answer the requests of each item in `backends/python_subsets_point_predicates.py`, `backends/sympy_subsets_point_predicates.py` and `backends/gap_subsets_point_predicates.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subsets_point_predicates.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/043-subsets-point-predicates.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/043-subsets-point-predicates.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.38: Subsets with a predicate on subsets; Core of subobjects of sets (2 of 3); Arrows of sets (2 of 3); and 1 more category
Deliverable: programs with claims for 7 obligations of `044-subsets-subset-predicates`, `042-core-subobjects-sets`, `009-linear-orders` and `041-arrows-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/044.object`; it asks the program for the example ((∅⊂[2], |A|=1) has Φ true at 2 subsets) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 34: T20033
Paths: contract.pin
Budget: 0.25h
- [ ] T20033 id = "T20033"
    order = 33
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20030"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.38. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.38. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 35: T20034
Paths: backends/*_subsets_subset_predicates.py, leaves.json, audits/044-subsets-subset-predicates.txt, tests/**
Budget: 2.25h
- [ ] T20034 id = "T20034"
    order = 34
    prerequisites = ["T20033", "dzackgarza/cas-dsl#30:T20047", "dzackgarza/cas-dsl#30:T20048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subsets with a predicate on subsets (044-subsets-subset-predicates). Role: leaf. Items: `044.object` (own algorithm), `044.transport` (own algorithm), `044.boolean-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [044-subsets-subset-predicates](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/044-subsets-subset-predicates.md) names the domain and the method. Answer the requests of each item in `backends/python_subsets_subset_predicates.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subsets_subset_predicates.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/044-subsets-subset-predicates.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/044-subsets-subset-predicates.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 36: T20035
Paths: backends/*_core_subobjects_sets.py, leaves.json, audits/042-core-subobjects-sets.txt, tests/**
Budget: 1.5h
- [ ] T20035 id = "T20035"
    order = 35
    prerequisites = ["T20033", "dzackgarza/cas-dsl#30:T20049"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of subobjects of sets (042-core-subobjects-sets). Role: leaf. Items: `042.contains` (own algorithm), `042.set-eq` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [042-core-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/042-core-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/042-core-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/042-core-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 37: T20036
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 0.75h
- [ ] T20036 id = "T20036"
    order = 36
    prerequisites = ["T20033", "dzackgarza/cas-dsl#30:T20050"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Linearly ordered sets (009-linear-orders). Role: leaf. Items: `009.linear-order` (Sage: FinitePoset.is_chain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 38: T20037
Paths: backends/*_arrows_sets.py, leaves.json, audits/041-arrows-sets.txt, tests/**
Budget: 0.75h
- [ ] T20037 id = "T20037"
    order = 37
    prerequisites = ["T20033", "dzackgarza/cas-dsl#30:T20051"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Arrows of sets (041-arrows-sets). Role: leaf. Items: `041.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [041-arrows-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/041-arrows-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/041-arrows-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/041-arrows-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.39: Slice of sets over B (1 of 2); Categories (2 of 5)
Deliverable: programs with claims for 11 obligations of `060-slice-sets` and `categories`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/060.object`; it asks the program for the example (n↦n mod 3 makes ℤ an object over ℤ/3) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 39: T20038
Paths: contract.pin
Budget: 0.25h
- [ ] T20038 id = "T20038"
    order = 38
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20033"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.39. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.39. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 40: T20039
Paths: backends/*_slice_sets.py, leaves.json, audits/060-slice-sets.txt, tests/**
Budget: 3h
- [ ] T20039 id = "T20039"
    order = 39
    prerequisites = ["T20038", "dzackgarza/cas-dsl#30:T20054"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Slice of sets over B (060-slice-sets), part 1 of 2. Role: leaf. Items: `060.object` (Sage: SetsWithGrading), `060.morphism` (own algorithm), `060.base-change` (CAP: FiberProduct), `060.to-families` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [060-slice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/060-slice-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_slice_sets.py`, `backends/python_slice_sets.py` and `backends/gap_slice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_slice_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/060-slice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/060-slice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 41: T20040
Paths: backends/*_slice_sets.py, leaves.json, audits/060-slice-sets.txt, tests/**
Budget: 0.75h
- [ ] T20040 id = "T20040"
    order = 40
    prerequisites = ["T20038", "dzackgarza/cas-dsl#30:T20055"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Slice of sets over B (060-slice-sets), part 2 of 2. Role: leaf. Items: `060.dependent-product` (CAP: ExponentialOnObjects case A→1 constant family). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [060-slice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/060-slice-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_slice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_slice_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/060-slice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/060-slice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 42: T20041
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 3h
- [ ] T20041 id = "T20041"
    order = 41
    prerequisites = ["T20038", "dzackgarza/cas-dsl#30:T20057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Categories (categories), part 1 of 2. Role: leaf. Items: `categories.natural-transformation` (CAP: NaturalTransformation AddNaturalTransformationFunction …), `categories.opposite` (Sage: reversed), `categories.product` (CAP: IsCapProductCategory), `categories.hom-functor` (Sage: Homset Hom End domain codomain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/gap_categories.py` and `backends/sage_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 43: T20042
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 1.5h
- [ ] T20042 id = "T20042"
    order = 42
    prerequisites = ["T20038", "dzackgarza/cas-dsl#30:T20057", "dzackgarza/cas-dsl#30:T20058"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Categories (categories), part 2 of 2. Role: leaf. Items: `categories.functor-category` (own algorithm), `categories.adjunction` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/python_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.40: Coslice of sets under B; Pointed sets (1 of 2); Core of pointed sets (1 of 2)
Deliverable: programs with claims for 6 obligations of `061-coslice-sets`, `062-pointed-sets` and `063-core-pointed-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/061.morphism`; it asks the program for the example (n↦5n preserves 0 but not 1, so it is a map under {0} only) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 44: T20043
Paths: contract.pin
Budget: 0.25h
- [ ] T20043 id = "T20043"
    order = 43
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20037"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.40. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.40. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 45: T20044
Paths: backends/*_coslice_sets.py, leaves.json, audits/061-coslice-sets.txt, tests/**
Budget: 2.25h
- [ ] T20044 id = "T20044"
    order = 44
    prerequisites = ["T20043", "dzackgarza/cas-dsl#30:T20061"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Coslice of sets under B (061-coslice-sets). Role: leaf. Items: `061.object` (own algorithm), `061.morphism` (own algorithm), `061.cobase-change` (CAP: Pushout). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [061-coslice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/061-coslice-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_coslice_sets.py` and `backends/gap_coslice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_coslice_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/061-coslice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/061-coslice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 46: T20045
Paths: backends/*_pointed_sets.py, leaves.json, audits/062-pointed-sets.txt, tests/**
Budget: 1.5h
- [ ] T20045 id = "T20045"
    order = 45
    prerequisites = ["T20043", "dzackgarza/cas-dsl#30:T20063"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Pointed sets (062-pointed-sets). Role: leaf. Items: `062.pointed-set` (Sage: PointedSets), `062.zero-object` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [062-pointed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/062-pointed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_pointed_sets.py` and `backends/python_pointed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_pointed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/062-pointed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/062-pointed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 47: T20046
Paths: backends/*_core_pointed_sets.py, leaves.json, audits/063-core-pointed-sets.txt, tests/**
Budget: 0.75h
- [ ] T20046 id = "T20046"
    order = 46
    prerequisites = ["T20043", "dzackgarza/cas-dsl#30:T20066"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of pointed sets (063-core-pointed-sets). Role: leaf. Items: `063.iso` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [063-core-pointed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/063-core-pointed-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_pointed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_pointed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/063-core-pointed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/063-core-pointed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.41: Endofunctors of sets (1 of 4)
Deliverable: programs with claims for 11 obligations of `064-endofunctors-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/064.evaluate`; it asks the program for the example (ev_{[2]}(List) contains (0,1,1)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 48: T20047
Paths: contract.pin
Budget: 0.25h
- [ ] T20047 id = "T20047"
    order = 47
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20040"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.41. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.41. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 49: T20048
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 3h
- [ ] T20048 id = "T20048"
    order = 48
    prerequisites = ["T20047", "dzackgarza/cas-dsl#30:T20069"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Endofunctors of sets (064-endofunctors-sets), part 1 of 3. Role: leaf. Items: `064.functor` (CAP: CapFunctor), `064.transformation` (CAP: NaturalTransformation), `064.evaluate` (CAP: ApplyFunctor ApplyNaturalTransformation), `064.compose` (CAP: PreCompose). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 50: T20049
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 3h
- [ ] T20049 id = "T20049"
    order = 49
    prerequisites = ["T20047", "dzackgarza/cas-dsl#30:T20069", "dzackgarza/cas-dsl#30:T20070"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Endofunctors of sets (064-endofunctors-sets), part 2 of 3. Role: leaf. Items: `064.vertical-composite` (CAP: NaturalTransformation), `064.horizontal-composite` (CAP: HorizontalPreComposeNaturalTransformationWithFunctor …), `064.product-exponential-adjunction` (CAP: CartesianLeftEvaluationMorphism CartesianLeftCoevaluationMorphism), `064.powerset-functors` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py` and `backends/sage_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 51: T20050
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 2.25h
- [ ] T20050 id = "T20050"
    order = 50
    prerequisites = ["T20047", "dzackgarza/cas-dsl#30:T20070", "dzackgarza/cas-dsl#30:T20071"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Endofunctors of sets (064-endofunctors-sets), part 3 of 3. Role: leaf. Items: `064.monad` (CAP: NaturalTransformation), `064.list-functor` (Sage: FiniteWords), `064.list-reversal` (GAP: Reversed). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py` and `backends/sage_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.42: Cardinalities (1 of 2); Cardinals (2 of 3)
Deliverable: programs with claims for 1 obligation of `004-cardinalities`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/004.order`; it asks the program for the example and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 52: T20051
Paths: contract.pin
Budget: 0.25h
- [ ] T20051 id = "T20051"
    order = 51
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20042"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.42. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.42. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 53: T20052
Paths: backends/*_cardinalities.py, leaves.json, audits/004-cardinalities.txt, tests/**
Budget: 0.75h
- [ ] T20052 id = "T20052"
    order = 52
    prerequisites = ["T20051", "dzackgarza/cas-dsl#30:T20074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Cardinalities (004-cardinalities). Role: leaf. Items: `004.order` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [004-cardinalities](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/004-cardinalities.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinalities.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinalities.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/004-cardinalities.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/004-cardinalities.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.43: Enumerated sets (1 of 3); Countable sets (1 of 3)
Deliverable: programs with claims for 11 obligations of `046-enumerated-sets` and `045-countable-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/046.to-list`; it asks the program for the example (list([2]×[2])=((0,0),(0,1),(1,0),(1,1))) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 54: T20053
Paths: contract.pin
Budget: 0.25h
- [ ] T20053 id = "T20053"
    order = 53
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20046"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.43. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.43. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 55: T20054
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 3h
- [ ] T20054 id = "T20054"
    order = 54
    prerequisites = ["T20053", "dzackgarza/cas-dsl#30:T20078", "dzackgarza/cas-dsl#30:T20079"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Enumerated sets (046-enumerated-sets), part 1 of 3. Role: leaf. Items: `046.to-list` (Sage: list tuple), `046.from-encoding` (GAP: EnumeratorByFunctions), `046.realized-positions` (own algorithm), `046.subset-traversal` (Sage: ConditionSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_enumerated_sets.py`, `backends/gap_enumerated_sets.py` and `backends/python_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 56: T20055
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 3h
- [ ] T20055 id = "T20055"
    order = 55
    prerequisites = ["T20053", "dzackgarza/cas-dsl#30:T20080", "dzackgarza/cas-dsl#30:T20081"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Enumerated sets (046-enumerated-sets), part 2 of 3. Role: leaf. Items: `046.box-traversal` (Haskell universe: box order not provided, diagonal order only diagonals), `046.coproduct-traversal` (Sage: DisjointUnionEnumeratedSets), `046.word-traversal` (Sage: Compositions), `046.finite-subsets-traversal` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/haskell_enumerated_sets.py` and `backends/sage_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 57: T20056
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 0.75h
- [ ] T20056 id = "T20056"
    order = 56
    prerequisites = ["T20053", "dzackgarza/cas-dsl#30:T20081"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Enumerated sets (046-enumerated-sets), part 3 of 3. Role: leaf. Items: `046.induced-order` (Sage: le). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 58: T20057
Paths: backends/*_countable_sets.py, leaves.json, audits/045-countable-sets.txt, tests/**
Budget: 1.5h
- [ ] T20057 id = "T20057"
    order = 57
    prerequisites = ["T20053", "dzackgarza/cas-dsl#30:T20082"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Countable sets (045-countable-sets). Role: leaf. Items: `045.finite-limits` (own algorithm), `045.countable-colimits` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [045-countable-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/045-countable-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_countable_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_countable_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/045-countable-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/045-countable-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.44: Enumerated sets with monotone maps (1 of 3); Enumerated sets with enumeration-preserving maps (1 of 2); Listed sets; and 2 more categories
Deliverable: programs with claims for 9 obligations of `067-enumerated-monotone-sets` and `listed-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/067.monotone-map`; it asks the program for the example (n↦⌊n/2⌋ on ℕ is monotone) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 59: T20058
Paths: contract.pin
Budget: 0.25h
- [ ] T20058 id = "T20058"
    order = 58
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20049"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.44. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.44. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 60: T20059
Paths: backends/*_enumerated_monotone_sets.py, leaves.json, audits/067-enumerated-monotone-sets.txt, tests/**
Budget: 1.5h
- [ ] T20059 id = "T20059"
    order = 59
    prerequisites = ["T20058", "dzackgarza/cas-dsl#30:T20086"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Enumerated sets with monotone maps (067-enumerated-monotone-sets). Role: leaf. Items: `067.monotone-map` (own algorithm), `067.count-monotone-maps` (Sage: IntegerVectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [067-enumerated-monotone-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/067-enumerated-monotone-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_enumerated_monotone_sets.py` and `backends/sage_enumerated_monotone_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_monotone_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/067-enumerated-monotone-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/067-enumerated-monotone-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 61: T20060
Paths: backends/*_listed_sets.py, leaves.json, audits/listed-sets.txt, tests/**
Budget: 3h
- [ ] T20060 id = "T20060"
    order = 60
    prerequisites = ["T20058", "dzackgarza/cas-dsl#30:T20089", "dzackgarza/cas-dsl#30:T20090"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Listed sets (listed-sets), part 1 of 2. Role: leaf. Items: `listed-sets.listing` (Sage: RecursivelyEnumeratedSet), `listed-sets.from-enumeration` (own algorithm), `listed-sets.deduplicate` (Sage: EnumeratedSetFromIterator), `listed-sets.semi-decide-member` (Sage: __contains__). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [listed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/listed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_listed_sets.py` and `backends/python_listed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_listed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/listed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/listed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 62: T20061
Paths: backends/*_listed_sets.py, leaves.json, audits/listed-sets.txt, tests/**
Budget: 2.25h
- [ ] T20061 id = "T20061"
    order = 61
    prerequisites = ["T20058", "dzackgarza/cas-dsl#30:T20090", "dzackgarza/cas-dsl#30:T20091"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Listed sets (listed-sets), part 2 of 2. Role: leaf. Items: `listed-sets.image` (Sage: ImageSubobject), `listed-sets.countable-coproduct` (Haskell universe: diagonal), `listed-sets.pullback` (Sage: ConditionSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [listed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/listed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_listed_sets.py` and `backends/haskell_listed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_listed_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/listed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/listed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.45: Core of sets (2 of 4); Finite sets (2 of 4)
Deliverable: programs with claims for 1 obligation of `002-core-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/002.reversal`; it asks the program for the example (rev_4(0)=3, and it is an even permutation with 2 transpositions) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 63: T20062
Paths: contract.pin
Budget: 0.25h
- [ ] T20062 id = "T20062"
    order = 62
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20051"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.45. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.45. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 64: T20063
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 0.75h
- [ ] T20063 id = "T20063"
    order = 63
    prerequisites = ["T20062", "dzackgarza/cas-dsl#30:T20094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of sets (002-core-sets). Role: leaf. Items: `002.reversal` (GAP: Reversed). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.46: Quotients of sets (2 of 3); Sets with relations (1 of 3)
Deliverable: programs with claims for 12 obligations of `073-quotients-sets` and `relations-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/073.from-relation`; it asks the program for the example (a~b iff a−b even on ℤ: two classes) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 65: T20064
Paths: contract.pin
Budget: 0.25h
- [ ] T20064 id = "T20064"
    order = 64
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20054"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.46. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.46. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 66: T20065
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 3h
- [ ] T20065 id = "T20065"
    order = 65
    prerequisites = ["T20064", "dzackgarza/cas-dsl#30:T20098", "dzackgarza/cas-dsl#30:T20099"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quotients of sets (073-quotients-sets), part 1 of 2. Role: leaf. Items: `073.from-surjection` (GAP: IsSurjective), `073.from-relation` (Sage: DisjointSet), `073.inclusion-to-arrows` (own algorithm), `073.descend` (CAP: UniversalMorphismFromCoequalizer). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_sets.py`, `backends/sage_quotients_sets.py` and `backends/python_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 67: T20066
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 2.25h
- [ ] T20066 id = "T20066"
    order = 66
    prerequisites = ["T20064", "dzackgarza/cas-dsl#30:T20099"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quotients of sets (073-quotients-sets), part 2 of 2. Role: leaf. Items: `073.kernel-pair` (GAP: EquivalenceRelationByRelation from a supplied relation), `073.class` (Sage: root_to_elements_dict), `073.equivalent` (Sage: find). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_sets.py` and `backends/sage_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 68: T20067
Paths: backends/*_relations_sets.py, leaves.json, audits/relations-sets.txt, tests/**
Budget: 3h
- [ ] T20067 id = "T20067"
    order = 67
    prerequisites = ["T20064", "dzackgarza/cas-dsl#30:T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with relations (relations-sets), part 1 of 2. Role: leaf. Items: `relations-sets.relation` (GAP: BinaryRelationByElements BinaryRelationOnPoints), `relations-sets.compose` (GAP: CompositionMapping), `relations-sets.converse` (GAP: InverseGeneralMapping), `relations-sets.graph` (GAP: UnderlyingRelation IsMapping IsSingleValued IsTotal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [relations-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/relations-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_relations_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_relations_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/relations-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/relations-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 69: T20068
Paths: backends/*_relations_sets.py, leaves.json, audits/relations-sets.txt, tests/**
Budget: 0.75h
- [ ] T20068 id = "T20068"
    order = 68
    prerequisites = ["T20064", "dzackgarza/cas-dsl#30:T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with relations (relations-sets), part 2 of 2. Role: leaf. Items: `relations-sets.properties` (GAP: IsReflexiveBinaryRelation IsSymmetricBinaryRelation IsTransitiveBinaryRelation …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [relations-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/relations-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_relations_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_relations_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/relations-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/relations-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.47: Sets with partial maps (1 of 2); Sets with relations (2 of 3); Diagrams of sets (1 of 2); and 1 more category
Deliverable: programs with claims for 10 obligations of `partial-maps-sets`, `categories` and `diagrams-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/partial-maps-sets.map`; it asks the program for the example (x↦1/x on ℚ with domain ℚ∖{0}) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 70: T20069
Paths: contract.pin
Budget: 0.25h
- [ ] T20069 id = "T20069"
    order = 69
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20058"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.47. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.47. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 71: T20070
Paths: backends/*_partial_maps_sets.py, leaves.json, audits/partial-maps-sets.txt, tests/**
Budget: 3h
- [ ] T20070 id = "T20070"
    order = 70
    prerequisites = ["T20069", "dzackgarza/cas-dsl#30:T20104"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with partial maps (partial-maps-sets), part 1 of 2. Role: leaf. Items: `partial-maps-sets.map` (Sage: SetsWithPartialMaps), `partial-maps-sets.compose` (GAP: CompositionMapping), `partial-maps-sets.domain-of-definition` (GAP: PreImagesRange), `partial-maps-sets.to-pointed` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [partial-maps-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/partial-maps-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_maps_sets.py`, `backends/gap_partial_maps_sets.py` and `backends/python_partial_maps_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_maps_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/partial-maps-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/partial-maps-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 72: T20071
Paths: backends/*_partial_maps_sets.py, leaves.json, audits/partial-maps-sets.txt, tests/**
Budget: 0.75h
- [ ] T20071 id = "T20071"
    order = 71
    prerequisites = ["T20069", "dzackgarza/cas-dsl#30:T20104"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with partial maps (partial-maps-sets), part 2 of 2. Role: leaf. Items: `partial-maps-sets.from-pointed` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [partial-maps-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/partial-maps-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_maps_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_maps_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/partial-maps-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/partial-maps-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 73: T20072
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 0.75h
- [ ] T20072 id = "T20072"
    order = 72
    prerequisites = ["T20069", "dzackgarza/cas-dsl#30:T20107"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Categories (categories). Role: leaf. Items: `categories.underlying-quiver` (SymPy: Diagram composites of named morphisms). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/sympy_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 74: T20073
Paths: backends/*_diagrams_sets.py, leaves.json, audits/diagrams-sets.txt, tests/**
Budget: 3h
- [ ] T20073 id = "T20073"
    order = 73
    prerequisites = ["T20069", "dzackgarza/cas-dsl#30:T20108"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Diagrams of sets (diagrams-sets). Role: leaf. Items: `diagrams-sets.diagram` (CAP: CapFunctor), `diagrams-sets.pointwise-limits-and-colimits` (own algorithm), `diagrams-sets.limit-functor` (own algorithm), `diagrams-sets.colimit-functor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [diagrams-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/diagrams-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_diagrams_sets.py` and `backends/python_diagrams_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_diagrams_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/diagrams-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/diagrams-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.50: Preordered sets (2 of 3)
Deliverable: programs with claims for 12 obligations of `preorders`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/preorders.generated-preorder`; it asks the program for the example (generated by 1R2, 2R3 on {1,2,3}: 1 ≤ 3) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 75: T20074
Paths: contract.pin
Budget: 0.25h
- [ ] T20074 id = "T20074"
    order = 74
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20061"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.50. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.50. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 76: T20075
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
- [ ] T20075 id = "T20075"
    order = 75
    prerequisites = ["T20074", "dzackgarza/cas-dsl#30:T20115"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Preordered sets (preorders), part 1 of 3. Role: leaf. Items: `preorders.generated-preorder` (GAP: TransitiveClosureBinaryRelation), `preorders.monotone-map` (Sage: FinitePosets.ParentMethods.is_poset_morphism), `preorders.forget-to-sets` (own algorithm), `preorders.discrete` (Sage: Poset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/gap_preorders.py`, `backends/sage_preorders.py` and `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 77: T20076
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
- [ ] T20076 id = "T20076"
    order = 76
    prerequisites = ["T20074", "dzackgarza/cas-dsl#30:T20115", "dzackgarza/cas-dsl#30:T20116"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Preordered sets (preorders), part 2 of 3. Role: leaf. Items: `preorders.limit` (own algorithm), `preorders.colimit` (own algorithm), `preorders.hom-preorder` (own algorithm), `preorders.dual` (Sage: FinitePoset.dual). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/python_preorders.py` and `backends/sage_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 78: T20077
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
- [ ] T20077 id = "T20077"
    order = 77
    prerequisites = ["T20074", "dzackgarza/cas-dsl#30:T20116", "dzackgarza/cas-dsl#30:T20117"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Preordered sets (preorders), part 3 of 3. Role: leaf. Items: `preorders.antisymmetrization` (Sage: DiGraph.strongly_connected_components_digraph), `preorders.galois-connection` (own algorithm), `preorders.isomorphism` (Sage: FinitePoset.is_isomorphic), `preorders.is-total` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/sage_preorders.py` and `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.51: Partially ordered sets (2 of 5)
Deliverable: programs with claims for 15 obligations of `008-partial-orders`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/008.discrete`; it asks the program for the example (Hom(Δ{0,1}, {0<1}) has 4 elements) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 79: T20078
Paths: contract.pin
Budget: 0.25h
- [ ] T20078 id = "T20078"
    order = 78
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20064"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.51. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.51. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 80: T20079
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
- [ ] T20079 id = "T20079"
    order = 79
    prerequisites = ["T20078", "dzackgarza/cas-dsl#30:T20120", "dzackgarza/cas-dsl#30:T20121"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 1 of 4. Role: leaf. Items: `008.discrete` (Sage: Poset with an empty relation list), `008.le` (Sage: Posets.ParentMethods.le, ge), `008.lt` (Sage: Posets.ParentMethods.lt, gt), `008.strict-order-equivalence` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py` and `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 81: T20080
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
- [ ] T20080 id = "T20080"
    order = 80
    prerequisites = ["T20078", "dzackgarza/cas-dsl#30:T20121", "dzackgarza/cas-dsl#30:T20122"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 2 of 4. Role: leaf. Items: `008.limit` (own algorithm), `008.coproduct` (Sage: FinitePoset.disjoint_union), `008.subposet` (Sage: FinitePoset.subposet), `008.embedding` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 82: T20081
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
- [ ] T20081 id = "T20081"
    order = 81
    prerequisites = ["T20078", "dzackgarza/cas-dsl#30:T20122", "dzackgarza/cas-dsl#30:T20123"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 3 of 4. Role: leaf. Items: `008.is-induced-subposet` (Sage: FinitePoset.is_induced_subposet), `008.isomorphism` (Sage: FinitePoset.is_isomorphic), `008.transport` (Sage: FinitePoset.relabel, canonical_label), `008.lower-sets` (Sage: Posets.ParentMethods.is_order_ideal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 83: T20082
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 2.25h
- [ ] T20082 id = "T20082"
    order = 82
    prerequisites = ["T20078", "dzackgarza/cas-dsl#30:T20123"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 4 of 4. Role: leaf. Items: `008.principal-ideal` (Sage: Posets.ParentMethods.principal_order_ideal, principal_order_filter), `008.generated-lower-set` (Sage: Posets.ParentMethods.order_ideal, order_filter, directed_subset), `008.interval` (Sage: FinitePoset.interval, open_interval). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.52: Partially ordered sets (3 of 5); Linearly ordered sets (2 of 6)
Deliverable: programs with claims for 15 obligations of `008-partial-orders` and `009-linear-orders`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/008.covers`; it asks the program for the example (2 ⋖ 6 under divisibility) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 84: T20083
Paths: contract.pin
Budget: 0.25h
- [ ] T20083 id = "T20083"
    order = 83
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20068"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.52. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.52. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 85: T20084
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
- [ ] T20084 id = "T20084"
    order = 84
    prerequisites = ["T20083", "dzackgarza/cas-dsl#30:T20126"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 1 of 3. Role: leaf. Items: `008.covers` (Sage: FinitePoset.covers, cover_relations), `008.maximal-elements` (Sage: FinitePoset.maximal_elements, minimal_elements), `008.greatest-element` (Sage: FinitePoset.top, has_top, bottom, has_bottom), `008.upper-bounds` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py` and `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 86: T20085
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
- [ ] T20085 id = "T20085"
    order = 85
    prerequisites = ["T20083", "dzackgarza/cas-dsl#30:T20126", "dzackgarza/cas-dsl#30:T20127"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 2 of 3. Role: leaf. Items: `008.supremum` (own algorithm), `008.is-chain` (Sage: Posets.ParentMethods.is_chain_of_poset), `008.is-antichain` (Sage: Posets.ParentMethods.is_antichain_of_poset), `008.lexicographic-sum` (Sage: FinitePoset.lexicographic_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 87: T20086
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 2.25h
- [ ] T20086 id = "T20086"
    order = 86
    prerequisites = ["T20083", "dzackgarza/cas-dsl#30:T20127", "dzackgarza/cas-dsl#30:T20128"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders), part 3 of 3. Role: leaf. Items: `008.is-well-founded` (own algorithm), `008.is-semilattice-or-lattice` (Sage: FinitePoset.is_join_semilattice, is_meet_semilattice), `008.divisibility-order` (Macaulay2: Posets::divisorPoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py`, `backends/sage_partial_orders.py` and `backends/macaulay2_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 88: T20087
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 3h
- [ ] T20087 id = "T20087"
    order = 87
    prerequisites = ["T20083", "dzackgarza/cas-dsl#30:T20129", "dzackgarza/cas-dsl#30:T20130"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Linearly ordered sets (009-linear-orders). Role: leaf. Items: `009.finite-chain` (Macaulay2: Posets::chain), `009.finite-classification` (Sage: FinitePoset.sorted), `009.number-orders` (own algorithm), `009.limit` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/macaulay2_linear_orders.py`, `backends/sage_linear_orders.py` and `backends/python_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.53: Well-ordered sets (1 of 2); Finite posets (1 of 4); Well-ordered sets and isomorphisms (1 of 3); and 3 more categories
Deliverable: programs with claims for 8 obligations of `065-well-ordered-sets`, `008-partial-orders`, `finite-posets`, `linear-extensions` and `066-core-well-ordered-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/065.initial-segment`; it asks the program for the example (the proper lower sets of ω are the [n]) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 89: T20088
Paths: contract.pin
Budget: 0.25h
- [ ] T20088 id = "T20088"
    order = 88
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20074"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.53. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.53. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 90: T20089
Paths: backends/*_well_ordered_sets.py, leaves.json, audits/065-well-ordered-sets.txt, tests/**
Budget: 2.25h
- [ ] T20089 id = "T20089"
    order = 89
    prerequisites = ["T20088", "dzackgarza/cas-dsl#30:T20133"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Well-ordered sets (065-well-ordered-sets). Role: leaf. Items: `065.least-element` (own algorithm), `065.initial-segment` (own algorithm), `065.finite-and-omega-isomorphisms` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [065-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/065-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/065-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/065-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 91: T20090
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 0.75h
- [ ] T20090 id = "T20090"
    order = 90
    prerequisites = ["T20088", "dzackgarza/cas-dsl#30:T20135"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered sets (008-partial-orders). Role: leaf. Items: `008.lexicographic-power` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 92: T20091
Paths: backends/*_finite_posets.py, leaves.json, audits/finite-posets.txt, tests/**
Budget: 1.5h
- [ ] T20091 id = "T20091"
    order = 91
    prerequisites = ["T20088", "dzackgarza/cas-dsl#30:T20137"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finite posets (finite-posets). Role: leaf. Items: `finite-posets.is-finite` (own algorithm), `finite-posets.hasse-diagram` (Sage: FinitePoset.hasse_diagram, cover_relations_graph). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-posets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-posets.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_posets.py` and `backends/sage_finite_posets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_posets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-posets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-posets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 93: T20092
Paths: backends/*_linear_extensions.py, leaves.json, audits/linear-extensions.txt, tests/**
Budget: 0.75h
- [ ] T20092 id = "T20092"
    order = 92
    prerequisites = ["T20088", "dzackgarza/cas-dsl#30:T20138"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Posets with a chosen linear extension (linear-extensions). Role: leaf. Items: `linear-extensions.linear-extension` (Sage: FinitePoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [linear-extensions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/linear-extensions.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_extensions.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_extensions.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/linear-extensions.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/linear-extensions.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 94: T20093
Paths: backends/*_core_well_ordered_sets.py, leaves.json, audits/066-core-well-ordered-sets.txt, tests/**
Budget: 0.75h
- [ ] T20093 id = "T20093"
    order = 93
    prerequisites = ["T20088", "dzackgarza/cas-dsl#30:T20139"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Well-ordered sets and isomorphisms (066-core-well-ordered-sets). Role: leaf. Items: `066.core-isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [066-core-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/066-core-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/066-core-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/066-core-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.54: Ordinals (1 of 2); Well-ordered sets and isomorphisms (2 of 3); Magmas (1 of 5); and 1 more category
Deliverable: programs with claims for 16 obligations of `068-ordinals`, `066-core-well-ordered-sets`, `010-magmas` and `011-semigroups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/068.ordinal`; it asks the program for the example (3 is the type of {0,1,2}) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 95: T20094
Paths: contract.pin
Budget: 0.25h
- [ ] T20094 id = "T20094"
    order = 94
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20080"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.54. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.54. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 96: T20095
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 3h
- [ ] T20095 id = "T20095"
    order = 95
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20142"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ordinals (068-ordinals), part 1 of 3. Role: leaf. Items: `068.ordinal` (SymPy: sympy.sets.ordinals.Ordinal, OmegaPower, OrdinalOmega), `068.le` (SymPy: sympy.sets.ordinals.Ordinal comparison operators), `068.supremum` (own algorithm), `068.cardinality` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 97: T20096
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 3h
- [ ] T20096 id = "T20096"
    order = 96
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20142", "dzackgarza/cas-dsl#30:T20143"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ordinals (068-ordinals), part 2 of 3. Role: leaf. Items: `068.addition` (SymPy: sympy.sets.ordinals.Ordinal addition), `068.multiplication` (SymPy: sympy.sets.ordinals.Ordinal multiplication), `068.exponentiation` (SymPy: sympy.sets.ordinals.Ordinal powers), `068.subtraction-and-division` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 98: T20097
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 2.25h
- [ ] T20097 id = "T20097"
    order = 97
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20143"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ordinals (068-ordinals), part 3 of 3. Role: leaf. Items: `068.cantor-normal-form` (SymPy: sympy.sets.ordinals.Ordinal (stores this form)), `068.natural-sum` (own algorithm), `068.natural-product` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 99: T20098
Paths: backends/*_core_well_ordered_sets.py, leaves.json, audits/066-core-well-ordered-sets.txt, tests/**
Budget: 0.75h
- [ ] T20098 id = "T20098"
    order = 98
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20144"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Well-ordered sets and isomorphisms (066-core-well-ordered-sets). Role: leaf. Items: `066.order-type` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [066-core-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/066-core-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/066-core-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/066-core-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 100: T20099
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 2.25h
- [ ] T20099 id = "T20099"
    order = 99
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20145"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas). Role: leaf. Items: `010.magma` (GAP: MagmaByMultiplicationTable), `010.op` (GAP: Product), `010.is-associative` (GAP: IsAssociative). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 101: T20100
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 0.75h
- [ ] T20100 id = "T20100"
    order = 100
    prerequisites = ["T20094", "dzackgarza/cas-dsl#30:T20146"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semigroups (011-semigroups). Role: leaf. Items: `011.semigroup` (GAP: SemigroupByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.55: Enumerated sets with monotone maps (2 of 3); Bounded posets (1 of 2); Bounded lattices (1 of 2); and 5 more categories
Deliverable: programs with claims for 11 obligations of `bounded-posets`, `complete-lattices`, `join-semilattices`, `order-lattices`, `bounded-lattices`, `distributive-lattices` and 1 more, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/bounded-posets.bounded-poset`; it asks the program for the example (divisors of 12 with 0̂ = 1, 1̂ = 12) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 102: T20101
Paths: contract.pin
Budget: 0.25h
- [ ] T20101 id = "T20101"
    order = 101
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20088"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.55. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.55. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 103: T20102
Paths: backends/*_bounded_posets.py, leaves.json, audits/bounded-posets.txt, tests/**
Budget: 2.25h
- [ ] T20102 id = "T20102"
    order = 102
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20150"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bounded posets (bounded-posets). Role: leaf. Items: `bounded-posets.bounded-poset` (own algorithm), `bounded-posets.with-bounds` (Sage: FinitePoset.with_bounds), `bounded-posets.is-complemented-pair` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bounded-posets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bounded-posets.md) names the domain and the method. Answer the requests of each item in `backends/python_bounded_posets.py` and `backends/sage_bounded_posets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bounded_posets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bounded-posets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bounded-posets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 104: T20103
Paths: backends/*_complete_lattices.py, leaves.json, audits/complete-lattices.txt, tests/**
Budget: 0.75h
- [ ] T20103 id = "T20103"
    order = 103
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20151"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Complete lattices (complete-lattices). Role: leaf. Items: `complete-lattices.is-complete` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [complete-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/complete-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_complete_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_complete_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/complete-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/complete-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 105: T20104
Paths: backends/*_join_semilattices.py, leaves.json, audits/join-semilattices.txt, tests/**
Budget: 0.75h
- [ ] T20104 id = "T20104"
    order = 104
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20152"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Join-semilattices (join-semilattices). Role: leaf. Items: `join-semilattices.semilattice` (Sage: JoinSemilattice, FiniteJoinSemilattice, MeetSemilattice, FiniteMeetSemilattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [join-semilattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/join-semilattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_join_semilattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_join_semilattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/join-semilattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/join-semilattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 106: T20105
Paths: backends/*_order_lattices.py, leaves.json, audits/order-lattices.txt, tests/**
Budget: 0.75h
- [ ] T20105 id = "T20105"
    order = 105
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20153"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices (order-lattices). Role: leaf. Items: `order-lattices.lattice` (Sage: LatticePoset, FiniteLatticePoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [order-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/order-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_order_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_order_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/order-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/order-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 107: T20106
Paths: backends/*_bounded_lattices.py, leaves.json, audits/bounded-lattices.txt, tests/**
Budget: 2.25h
- [ ] T20106 id = "T20106"
    order = 106
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20154"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bounded lattices (bounded-lattices). Role: leaf. Items: `bounded-lattices.bounded-lattice` (own algorithm), `bounded-lattices.complement` (Sage: FiniteLatticePoset.complements), `bounded-lattices.is-complemented` (Sage: FiniteLatticePoset.is_complemented). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bounded-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bounded-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_bounded_lattices.py` and `backends/sage_bounded_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bounded_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bounded-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bounded-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 108: T20107
Paths: backends/*_distributive_lattices.py, leaves.json, audits/distributive-lattices.txt, tests/**
Budget: 0.75h
- [ ] T20107 id = "T20107"
    order = 107
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20155"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Distributive lattices (distributive-lattices). Role: leaf. Items: `distributive-lattices.is-distributive` (Sage: FiniteLatticePoset.is_distributive). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [distributive-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/distributive-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_distributive_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_distributive_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/distributive-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/distributive-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 109: T20108
Paths: backends/*_heyting_algebras.py, leaves.json, audits/heyting-algebras.txt, tests/**
Budget: 0.75h
- [ ] T20108 id = "T20108"
    order = 108
    prerequisites = ["T20101", "dzackgarza/cas-dsl#30:T20156"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Heyting algebras (heyting-algebras). Role: leaf. Items: `heyting-algebras.implication` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [heyting-algebras](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/heyting-algebras.md) names the domain and the method. Answer the requests of each item in `backends/python_heyting_algebras.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_heyting_algebras.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/heyting-algebras.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/heyting-algebras.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.56: Boolean algebras (1 of 5); Subobjects of sets (3 of 4); Unital magmas (1 of 3); and 3 more categories
Deliverable: programs with claims for 8 obligations of `007-boolean-algebras`, `006-subobjects-sets`, `unital-magmas`, `012-monoids`, `002-core-sets` and `ordered-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/007.complement`; it asks the program for the example (¬ is not the identity on 𝒫({1})) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 110: T20109
Paths: contract.pin
Budget: 0.25h
- [ ] T20109 id = "T20109"
    order = 109
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20095"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.56. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.56. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 111: T20110
Paths: backends/*_boolean_algebras.py, leaves.json, audits/007-boolean-algebras.txt, tests/**
Budget: 2.25h
- [ ] T20110 id = "T20110"
    order = 110
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20159"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Boolean algebras (007-boolean-algebras). Role: leaf. Items: `007.boolean-algebra` (own algorithm), `007.power-set` (Sage: posets.BooleanLattice for finite X), `007.complement` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [007-boolean-algebras](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/007-boolean-algebras.md) names the domain and the method. Answer the requests of each item in `backends/python_boolean_algebras.py` and `backends/sage_boolean_algebras.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_boolean_algebras.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/007-boolean-algebras.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/007-boolean-algebras.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 112: T20111
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 0.75h
- [ ] T20111 id = "T20111"
    order = 111
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20161"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of sets (006-subobjects-sets). Role: leaf. Items: `006.to-boolean-algebras` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 113: T20112
Paths: backends/*_unital_magmas.py, leaves.json, audits/unital-magmas.txt, tests/**
Budget: 0.75h
- [ ] T20112 id = "T20112"
    order = 112
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20162"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Unital magmas (unital-magmas). Role: leaf. Items: `unital-magmas.unital-magma` (GAP: MagmaWithOneByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unital-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unital-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_unital_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unital_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unital-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unital-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 114: T20113
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 0.75h
- [ ] T20113 id = "T20113"
    order = 113
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20163"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids (012-monoids). Role: leaf. Items: `012.monoid` (GAP: MonoidByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 115: T20114
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 0.75h
- [ ] T20114 id = "T20114"
    order = 114
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20164"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of sets (002-core-sets). Role: leaf. Items: `002.endomorphism-monoid` (Sage: FiniteSetEndoMaps_N FiniteSetEndoMaps_Set). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 116: T20115
Paths: backends/*_ordered_monoids.py, leaves.json, audits/ordered-monoids.txt, tests/**
Budget: 0.75h
- [ ] T20115 id = "T20115"
    order = 115
    prerequisites = ["T20109", "dzackgarza/cas-dsl#30:T20165"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Partially ordered monoids (ordered-monoids). Role: leaf. Items: `ordered-monoids.is-compatible` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [ordered-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/ordered-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_ordered_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordered_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/ordered-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/ordered-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.57: Magmas (2 of 5)
Deliverable: programs with claims for 14 obligations of `010-magmas`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.forget-to-sets`; it asks the program for the example (a bijective homomorphism has a homomorphic inverse) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 117: T20116
Paths: contract.pin
Budget: 0.25h
- [ ] T20116 id = "T20116"
    order = 116
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20098"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.57. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.57. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 118: T20117
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
- [ ] T20117 id = "T20117"
    order = 117
    prerequisites = ["T20116", "dzackgarza/cas-dsl#30:T20168"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 1 of 4. Role: leaf. Items: `010.forget-to-sets` (own algorithm), `010.hom` (GAP: MagmaHomomorphismByFunctionNC), `010.hom-set` (own algorithm), `010.is-homomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/python_magmas.py` and `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 119: T20118
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
- [ ] T20118 id = "T20118"
    order = 118
    prerequisites = ["T20116", "dzackgarza/cas-dsl#30:T20168", "dzackgarza/cas-dsl#30:T20169", "dzackgarza/cas-dsl#30:T20170"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 2 of 4. Role: leaf. Items: `010.is-isomorphic` (GAP Semigroups: IsomorphismSemigroups), `010.submagma` (GAP: Submagma), `010.congruence` (GAP: MagmaCongruenceByGeneratingPairs), `010.generated-congruence` (GAP: MagmaCongruenceByGeneratingPairs). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 120: T20119
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
- [ ] T20119 id = "T20119"
    order = 119
    prerequisites = ["T20116", "dzackgarza/cas-dsl#30:T20170"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 3 of 4. Role: leaf. Items: `010.quotient` (GAP: NaturalHomomorphismByNormalSubgroup), `010.kernel-congruence` (own algorithm), `010.coequalizer` (own algorithm), `010.free-magma` (GAP: FreeMagma). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py` and `backends/python_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 121: T20120
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 1.5h
- [ ] T20120 id = "T20120"
    order = 120
    prerequisites = ["T20116", "dzackgarza/cas-dsl#30:T20170", "dzackgarza/cas-dsl#30:T20171"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 4 of 4. Role: leaf. Items: `010.free-adjunction` (GAP: MappedWord), `010.generated-submagma` (GAP: Submagma). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.58: Magmas (3 of 5); Unital magmas (2 of 3)
Deliverable: programs with claims for 8 obligations of `010-magmas` and `unital-magmas`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.finitely-generated`; it asks the program for the example ((ℤ_{>0},+) is generated by 1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 122: T20121
Paths: contract.pin
Budget: 0.25h
- [ ] T20121 id = "T20121"
    order = 121
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20101"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.58. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.58. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 123: T20122
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
- [ ] T20122 id = "T20122"
    order = 122
    prerequisites = ["T20121", "dzackgarza/cas-dsl#30:T20174"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 1 of 2. Role: leaf. Items: `010.finitely-generated` (GAP: IsFinitelyGeneratedMagma), `010.opposite` (GAP Semigroups: DualSemigroup), `010.is-commutative` (Sage: is_commutative), `010.has-unit` (GAP: MultiplicativeNeutralElement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py` and `backends/sage_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 124: T20123
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 2.25h
- [ ] T20123 id = "T20123"
    order = 123
    prerequisites = ["T20121", "dzackgarza/cas-dsl#30:T20174", "dzackgarza/cas-dsl#30:T20175"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas (010-magmas), part 2 of 2. Role: leaf. Items: `010.idempotents` (Sage: idempotents), `010.center` (GAP: Centre), `010.centralizer` (GAP: Centralizer). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_magmas.py` and `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 125: T20124
Paths: backends/*_unital_magmas.py, leaves.json, audits/unital-magmas.txt, tests/**
Budget: 0.75h
- [ ] T20124 id = "T20124"
    order = 124
    prerequisites = ["T20121", "dzackgarza/cas-dsl#30:T20176"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Unital magmas (unital-magmas). Role: leaf. Items: `unital-magmas.one` (Sage: one). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unital-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unital-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_unital_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unital_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unital-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unital-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.59: Semigroups (2 of 4)
Deliverable: programs with claims for 7 obligations of `011-semigroups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/011.forget-to-magmas`; it asks the program for the example (a magma isomorphism from a semigroup to M makes M a semigroup) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 126: T20125
Paths: contract.pin
Budget: 0.25h
- [ ] T20125 id = "T20125"
    order = 125
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20103"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.59. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.59. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 127: T20126
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 3h
- [ ] T20126 id = "T20126"
    order = 126
    prerequisites = ["T20125", "dzackgarza/cas-dsl#30:T20180", "dzackgarza/cas-dsl#30:T20181"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semigroups (011-semigroups), part 1 of 2. Role: leaf. Items: `011.forget-to-magmas` (own algorithm), `011.free-semigroup` (GAP: FreeSemigroup), `011.free-adjunction` (own algorithm), `011.coproduct` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/python_semigroups.py` and `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 128: T20127
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 2.25h
- [ ] T20127 id = "T20127"
    order = 127
    prerequisites = ["T20125", "dzackgarza/cas-dsl#30:T20181"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semigroups (011-semigroups), part 2 of 2. Role: leaf. Items: `011.ideal` (Sage: ideal), `011.green-preorders` (Sage: succ_generators), `011.natural-idempotent-order` (GAP Semigroups: NaturalPartialOrder). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/sage_semigroups.py` and `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.60: Monoids (2 of 5)
Deliverable: programs with claims for 11 obligations of `012-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/012.free-monoid`; it asks the program for the example (S={0,1}: 4 words of length 2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 129: T20128
Paths: contract.pin
Budget: 0.25h
- [ ] T20128 id = "T20128"
    order = 128
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20106"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.60. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.60. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 130: T20129
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 3h
- [ ] T20129 id = "T20129"
    order = 129
    prerequisites = ["T20128", "dzackgarza/cas-dsl#30:T20185"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids (012-monoids), part 1 of 3. Role: leaf. Items: `012.free-monoid` (Sage: FreeMonoid), `012.free-adjunction` (own algorithm), `012.word-letters` (Sage: support, leading_support, trailing_support), `012.reversal` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_monoids.py` and `backends/python_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 131: T20130
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 3h
- [ ] T20130 id = "T20130"
    order = 130
    prerequisites = ["T20128", "dzackgarza/cas-dsl#30:T20186"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids (012-monoids), part 2 of 3. Role: leaf. Items: `012.is-unit` (Sage: is_unit), `012.submonoid` (Sage: submonoid), `012.order` (Sage: multiplicative_order), `012.discrete-log` (Sage: discrete_log). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 132: T20131
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 2.25h
- [ ] T20131 id = "T20131"
    order = 131
    prerequisites = ["T20128", "dzackgarza/cas-dsl#30:T20187"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids (012-monoids), part 3 of 3. Role: leaf. Items: `012.coproduct` (GAP: FreeProduct), `012.endomorphism-monoid` (GAP: FullTransformationSemigroup), `012.action` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py` and `backends/python_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.61: Additive magmas (1 of 2); Additive semigroups (1 of 2); Additive monoids (1 of 2)
Deliverable: programs with claims for 4 obligations of `014-additive-magmas`, `015-additive-semigroups` and `016-additive-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/014.additive-magma`; it asks the program for the example ((ℤ,+) and (ℤ,−)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 133: T20132
Paths: contract.pin
Budget: 0.25h
- [ ] T20132 id = "T20132"
    order = 132
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20110"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.61. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.61. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 134: T20133
Paths: backends/*_additive_magmas.py, leaves.json, audits/014-additive-magmas.txt, tests/**
Budget: 0.75h
- [ ] T20133 id = "T20133"
    order = 133
    prerequisites = ["T20132", "dzackgarza/cas-dsl#30:T20190"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Additive magmas (014-additive-magmas). Role: leaf. Items: `014.additive-magma` (Sage: AdditiveMagmas, GAP declares additive magmas in lib/addmagma.gd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [014-additive-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/014-additive-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/014-additive-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/014-additive-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 135: T20134
Paths: backends/*_additive_semigroups.py, leaves.json, audits/015-additive-semigroups.txt, tests/**
Budget: 0.75h
- [ ] T20134 id = "T20134"
    order = 134
    prerequisites = ["T20132", "dzackgarza/cas-dsl#30:T20192"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Additive semigroups (015-additive-semigroups). Role: leaf. Items: `015.additive-semigroup` (Sage: AdditiveSemigroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [015-additive-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/015-additive-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/015-additive-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/015-additive-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 136: T20135
Paths: backends/*_additive_monoids.py, leaves.json, audits/016-additive-monoids.txt, tests/**
Budget: 1.5h
- [ ] T20135 id = "T20135"
    order = 135
    prerequisites = ["T20132", "dzackgarza/cas-dsl#30:T20193"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Additive monoids (016-additive-monoids). Role: leaf. Items: `016.additive-monoid` (Sage: AdditiveMonoids), `016.multiplicative` (Sage: GroupExp). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [016-additive-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/016-additive-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/016-additive-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/016-additive-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.62: Commutative monoids (1 of 5); Additive commutative monoids (1 of 2); Linearly ordered sets (4 of 6)
Deliverable: programs with claims for 10 obligations of `021-commutative-monoids`, `018-additive-commutative-monoids` and `009-linear-orders`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/021.abelianization`; it asks the program for the example (the abelianization of S₃ is ℤ/2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 137: T20136
Paths: contract.pin
Budget: 0.25h
- [ ] T20136 id = "T20136"
    order = 136
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20114"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.62. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.62. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 138: T20137
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 3h
- [ ] T20137 id = "T20137"
    order = 137
    prerequisites = ["T20136", "dzackgarza/cas-dsl#30:T20197", "dzackgarza/cas-dsl#30:T20198"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative monoids (021-commutative-monoids), part 1 of 2. Role: leaf. Items: `021.commutative-monoid` (GAP: IsCommutative), `021.abelianization` (own algorithm), `021.free-commutative-monoid` (Sage: FreeAbelianMonoid), `021.biproduct` (Sage: CommutativeAdditiveGroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_commutative_monoids.py`, `backends/python_commutative_monoids.py` and `backends/sage_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 139: T20138
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 2.25h
- [ ] T20138 id = "T20138"
    order = 138
    prerequisites = ["T20136", "dzackgarza/cas-dsl#30:T20198"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative monoids (021-commutative-monoids), part 2 of 2. Role: leaf. Items: `021.hom-monoid` (own algorithm), `021.divisibility` (Sage: divides), `021.irreducible-and-prime` (GAP: IsPrimeInt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_monoids.py`, `backends/sage_commutative_monoids.py` and `backends/gap_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 140: T20139
Paths: backends/*_additive_commutative_monoids.py, leaves.json, audits/018-additive-commutative-monoids.txt, tests/**
Budget: 0.75h
- [ ] T20139 id = "T20139"
    order = 139
    prerequisites = ["T20136", "dzackgarza/cas-dsl#30:T20199"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Additive commutative monoids (018-additive-commutative-monoids). Role: leaf. Items: `018.additive-commutative-monoid` (Sage: CommutativeAdditiveMonoids). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [018-additive-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/018-additive-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_commutative_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/018-additive-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/018-additive-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 141: T20140
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 1.5h
- [ ] T20140 id = "T20140"
    order = 140
    prerequisites = ["T20136", "dzackgarza/cas-dsl#30:T20200"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Linearly ordered sets (009-linear-orders). Role: leaf. Items: `009.monomial-order` (Sage: TermOrder.is_global, matrix, sortkey, Singular orderings), `009.named-monomial-orders` (Sage: TermOrder.sortkey_lex, sortkey_deglex, sortkey_degrevlex, sortkey_block). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.63: Monoids with chosen generators and relations (1 of 3)
Deliverable: programs with claims for 8 obligations of `presented-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/presented-monoids.presentation`; it asks the program for the example (⟨a|a³=a⟩ has 3 elements) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 142: T20141
Paths: contract.pin
Budget: 0.25h
- [ ] T20141 id = "T20141"
    order = 141
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20116"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.63. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.63. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 143: T20142
Paths: backends/*_presented_monoids.py, leaves.json, audits/presented-monoids.txt, tests/**
Budget: 3h
- [ ] T20142 id = "T20142"
    order = 142
    prerequisites = ["T20141", "dzackgarza/cas-dsl#30:T20203"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids with chosen generators and relations (presented-monoids), part 1 of 2. Role: leaf. Items: `presented-monoids.presentation` (GAP: FactorFreeMonoidByRelations), `presented-monoids.generators` (Sage: monoid_generators), `presented-monoids.lift` (own algorithm), `presented-monoids.word-problem` (GAP: ReducedForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presented-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presented-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_presented_monoids.py`, `backends/sage_presented_monoids.py` and `backends/python_presented_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presented_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presented-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presented-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 144: T20143
Paths: backends/*_presented_monoids.py, leaves.json, audits/presented-monoids.txt, tests/**
Budget: 3h
- [ ] T20143 id = "T20143"
    order = 143
    prerequisites = ["T20141", "dzackgarza/cas-dsl#30:T20203", "dzackgarza/cas-dsl#30:T20204"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids with chosen generators and relations (presented-monoids), part 2 of 2. Role: leaf. Items: `presented-monoids.rewriting-system` (Sage: RewritingSystem, rules, reduce), `presented-monoids.is-confluent` (Sage: is_confluent), `presented-monoids.knuth-bendix` (Sage: make_confluent), `presented-monoids.normal-form` (GAP: ReducedForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presented-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presented-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_presented_monoids.py` and `backends/gap_presented_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presented_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presented-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presented-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.64: Groups (1 of 6)
Deliverable: programs with claims for 14 obligations of `013-groups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/013.group`; it asks the program for the example (the units {1,3,5,7} mod 8 form a group) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 145: T20144
Paths: contract.pin
Budget: 0.25h
- [ ] T20144 id = "T20144"
    order = 144
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20119"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.64. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.64. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 146: T20145
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
- [ ] T20145 id = "T20145"
    order = 145
    prerequisites = ["T20144", "dzackgarza/cas-dsl#30:T20207"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 1 of 4. Role: leaf. Items: `013.group` (GAP: GroupByMultiplicationTable), `013.homomorphism` (Sage: GroupMorphismWithGensImages), `013.inverse` (Sage: inverse), `013.trivial-group` (Sage: is_trivial). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/gap_groups.py` and `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 147: T20146
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
- [ ] T20146 id = "T20146"
    order = 146
    prerequisites = ["T20144", "dzackgarza/cas-dsl#30:T20208", "dzackgarza/cas-dsl#30:T20209"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 2 of 4. Role: leaf. Items: `013.conjugation` (Sage: conjugate), `013.kernel` (Sage: kernel), `013.free-group` (Sage: FreeGroup, syllables), `013.free-adjunction` (GAP: GroupHomomorphismByImages). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py` and `backends/gap_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 148: T20147
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
- [ ] T20147 id = "T20147"
    order = 147
    prerequisites = ["T20144", "dzackgarza/cas-dsl#30:T20209", "dzackgarza/cas-dsl#30:T20210"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 3 of 4. Role: leaf. Items: `013.free-group-element-methods` (GAP: ExponentSumWord), `013.commutator` (Sage: commutator), `013.exponent` (Sage: exponent), `013.torsion` (GAP polycyclic: TorsionSubgroup, IsTorsionFree). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/gap_groups.py` and `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 149: T20148
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 1.5h
- [ ] T20148 id = "T20148"
    order = 148
    prerequisites = ["T20144", "dzackgarza/cas-dsl#30:T20210"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 4 of 4. Role: leaf. Items: `013.is-cyclic` (Sage: is_cyclic), `013.hom-set` (Sage: epimorphisms). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.65: Groups (2 of 6); Monoids (3 of 5)
Deliverable: programs with claims for 2 obligations of `013-groups` and `012-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/012.units`; it asks the program for the example ((ℤ/8,·)^×≅ℤ/2×ℤ/2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 150: T20149
Paths: contract.pin
Budget: 0.25h
- [ ] T20149 id = "T20149"
    order = 149
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20122"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.65. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.65. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 151: T20150
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 0.75h
- [ ] T20150 id = "T20150"
    order = 150
    prerequisites = ["T20149", "dzackgarza/cas-dsl#30:T20213"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups). Role: leaf. Items: `013.isomorphism` (Sage: is_isomorphic, isomorphism_to). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 152: T20151
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 0.75h
- [ ] T20151 id = "T20151"
    order = 151
    prerequisites = ["T20149", "dzackgarza/cas-dsl#30:T20214"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Monoids (012-monoids). Role: leaf. Items: `012.units` (GAP: Units). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.66: Subgroups (1 of 5)
Deliverable: programs with claims for 14 obligations of `040-subobjects-groups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/040.subgroup`; it asks the program for the example (A_n={σ: sign σ=1} is one in S_n) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 153: T20152
Paths: contract.pin
Budget: 0.25h
- [ ] T20152 id = "T20152"
    order = 152
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20125"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.66. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.66. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 154: T20153
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
- [ ] T20153 id = "T20153"
    order = 153
    prerequisites = ["T20152", "dzackgarza/cas-dsl#30:T20217"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subgroups (040-subobjects-groups), part 1 of 4. Role: leaf. Items: `040.subgroup` (Sage: subgroup, PermutationGroup_subgroup), `040.domain` (own algorithm), `040.membership` (Sage: is_subgroup), `040.image-preimage` (Sage: image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/python_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 155: T20154
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
- [ ] T20154 id = "T20154"
    order = 154
    prerequisites = ["T20152", "dzackgarza/cas-dsl#30:T20218"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subgroups (040-subobjects-groups), part 2 of 4. Role: leaf. Items: `040.lattice` (Sage: intersection), `040.comparison` (Sage: is_subgroup), `040.cosets` (Sage: cosets), `040.transversal` (Sage: transversals). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 156: T20155
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
- [ ] T20155 id = "T20155"
    order = 155
    prerequisites = ["T20152", "dzackgarza/cas-dsl#30:T20219"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subgroups (040-subobjects-groups), part 3 of 4. Role: leaf. Items: `040.normal-subgroup` (Sage: is_normal), `040.normal-closure` (GAP: NormalClosure, Core), `040.quotient-functor` (GAP: FactorGroup), `040.derived-subgroup` (Sage: commutator). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/gap_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 157: T20156
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 1.5h
- [ ] T20156 id = "T20156"
    order = 156
    prerequisites = ["T20152", "dzackgarza/cas-dsl#30:T20219"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subgroups (040-subobjects-groups), part 4 of 4. Role: leaf. Items: `040.derived-series` (Sage: derived_series), `040.lower-central-series` (Sage: lower_central_series). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.67: Sets with group action (1 of 3); Groups (3 of 6)
Deliverable: programs with claims for 15 obligations of `074-group-actions-sets` and `013-groups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/074.g-set`; it asks the program for the example (conjugation makes U(G) a G-set) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 158: T20157
Paths: contract.pin
Budget: 0.25h
- [ ] T20157 id = "T20157"
    order = 157
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20129"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.67. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.67. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 159: T20158
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 3h
- [ ] T20158 id = "T20158"
    order = 158
    prerequisites = ["T20157", "dzackgarza/cas-dsl#30:T20222", "dzackgarza/cas-dsl#30:T20223"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with group action (074-group-actions-sets), part 1 of 3. Role: leaf. Items: `074.g-set` (Sage: PermutationGroup_action), `074.regular-action` (GAP: RegularActionHomomorphism), `074.orbits` (Sage: orbit, orbits), `074.restriction` (GAP: RestrictedPerm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py` and `backends/gap_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 160: T20159
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 3h
- [ ] T20159 id = "T20159"
    order = 159
    prerequisites = ["T20157", "dzackgarza/cas-dsl#30:T20223"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with group action (074-group-actions-sets), part 2 of 3. Role: leaf. Items: `074.stabilizer` (Sage: stabilizer), `074.orbit-stabilizer` (GAP: OrbitStabilizer, OrbitStabilizerAlgorithm), `074.transporter` (Sage: representative_action), `074.canonical-representative` (Sage: canonical_relabeling). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py` and `backends/gap_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 161: T20160
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 0.75h
- [ ] T20160 id = "T20160"
    order = 160
    prerequisites = ["T20157", "dzackgarza/cas-dsl#30:T20224"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with group action (074-group-actions-sets), part 3 of 3. Role: leaf. Items: `074.transitivity` (Sage: is_transitive, is_semi_regular, is_regular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 162: T20161
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
- [ ] T20161 id = "T20161"
    order = 161
    prerequisites = ["T20157", "dzackgarza/cas-dsl#30:T20225"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 1 of 2. Role: leaf. Items: `013.standard-groups` (Sage: SymmetricGroup), `013.abelianization` (Sage: abelianization_map, abelian_invariants), `013.conjugacy-classes` (Sage: conjugacy_classes, conjugacy_classes_representatives), `013.is-conjugate` (Sage: are_conjugate, representative_action). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 163: T20162
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 1.5h
- [ ] T20162 id = "T20162"
    order = 162
    prerequisites = ["T20157", "dzackgarza/cas-dsl#30:T20225", "dzackgarza/cas-dsl#30:T20226"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups (013-groups), part 2 of 2. Role: leaf. Items: `013.is-simple` (Sage: is_simple), `013.is-solvable` (Sage: is_solvable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.68: Torsors (1 of 2); Groups and isomorphisms (1 of 2); Subgroups (2 of 5); and 1 more category
Deliverable: programs with claims for 11 obligations of `086-torsors`, `024-core-groups`, `040-subobjects-groups` and `074-group-actions-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/086.torsor`; it asks the program for the example ({x∈ℤ: x≡1 mod 2} is a 2ℤ-torsor) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 164: T20163
Paths: contract.pin
Budget: 0.25h
- [ ] T20163 id = "T20163"
    order = 163
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20134"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.68. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.68. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 165: T20164
Paths: backends/*_torsors.py, leaves.json, audits/086-torsors.txt, tests/**
Budget: 2.25h
- [ ] T20164 id = "T20164"
    order = 164
    prerequisites = ["T20163", "dzackgarza/cas-dsl#30:T20229"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsors (086-torsors). Role: leaf. Items: `086.torsor` (GAP: IsRegular), `086.morphisms` (own algorithm), `086.iso-bitorsor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [086-torsors](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/086-torsors.md) names the domain and the method. Answer the requests of each item in `backends/gap_torsors.py` and `backends/python_torsors.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_torsors.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/086-torsors.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/086-torsors.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 166: T20165
Paths: backends/*_core_groups.py, leaves.json, audits/024-core-groups.txt, tests/**
Budget: 3h
- [ ] T20165 id = "T20165"
    order = 165
    prerequisites = ["T20163", "dzackgarza/cas-dsl#30:T20230"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Groups and isomorphisms (024-core-groups). Role: leaf. Items: `024.isomorphism` (Sage: isomorphism_to), `024.automorphism-group` (Sage: automorphism_group), `024.endomorphism-monoid` (GAP: AllHomomorphismClasses), `024.inner-automorphisms` (GAP: InnerAutomorphismsAutomorphismGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [024-core-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/024-core-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_groups.py` and `backends/gap_core_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/024-core-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/024-core-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 167: T20166
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 1.5h
- [ ] T20166 id = "T20166"
    order = 166
    prerequisites = ["T20163", "dzackgarza/cas-dsl#30:T20231"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subgroups (040-subobjects-groups). Role: leaf. Items: `040.conjugate-subgroups` (Sage: are_conjugate), `040.characteristic-subgroups` (GAP: IsCharacteristicSubgroup, CharacteristicSubgroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/gap_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 168: T20167
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 1.5h
- [ ] T20167 id = "T20167"
    order = 167
    prerequisites = ["T20163", "dzackgarza/cas-dsl#30:T20233"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sets with group action (074-group-actions-sets). Role: leaf. Items: `074.cosets-as-g-sets` (GAP: FactorCosetAction), `074.fixed-points` (Sage: fixed_points). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_group_actions_sets.py` and `backends/sage_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.69: Homomorphisms of groups as objects; Subgroups (3 of 5); Additive groups
Deliverable: programs with claims for 7 obligations of `039-arrows-groups` and `017-additive-groups`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/039.arrow`; it asks the program for the example ((id,q): (G→G)→(G→G/N) is a square) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 169: T20168
Paths: contract.pin
Budget: 0.25h
- [ ] T20168 id = "T20168"
    order = 168
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20137"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.69. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.69. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 170: T20169
Paths: backends/*_arrows_groups.py, leaves.json, audits/039-arrows-groups.txt, tests/**
Budget: 3h
- [ ] T20169 id = "T20169"
    order = 169
    prerequisites = ["T20168", "dzackgarza/cas-dsl#30:T20236"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Homomorphisms of groups as objects (039-arrows-groups). Role: leaf. Items: `039.arrow` (own algorithm), `039.kernel` (GAP: Kernel), `039.fibre` (Sage: lift), `039.image` (GAP: Image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [039-arrows-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/039-arrows-groups.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_groups.py`, `backends/gap_arrows_groups.py` and `backends/sage_arrows_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/039-arrows-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/039-arrows-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 171: T20170
Paths: backends/*_additive_groups.py, leaves.json, audits/017-additive-groups.txt, tests/**
Budget: 2.25h
- [ ] T20170 id = "T20170"
    order = 170
    prerequisites = ["T20168", "dzackgarza/cas-dsl#30:T20239", "dzackgarza/cas-dsl#30:T20240"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Additive groups (017-additive-groups). Role: leaf. Items: `017.additive-group` (Sage: AdditiveGroups), `017.multiplicative` (Sage: GroupExp), `017.residue-groups` (Sage: AdditiveAbelianGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [017-additive-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/017-additive-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/017-additive-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/017-additive-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.70: Abelian groups (1 of 4); Core of sets (4 of 4); Commutative monoids (2 of 5); and 1 more category
Deliverable: programs with claims for 7 obligations of `088-abelian-groups`, `002-core-sets` and `021-commutative-monoids`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/002.automorphism-group`; it asks the program for the example (Aut(∅) and Aut([1]) are trivial, |Aut([4])|=24) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 172: T20171
Paths: contract.pin
Budget: 0.25h
- [ ] T20171 id = "T20171"
    order = 171
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20141"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.70. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.70. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 173: T20172
Paths: backends/*_abelian_groups.py, leaves.json, audits/088-abelian-groups.txt, tests/**
Budget: 1.5h
- [ ] T20172 id = "T20172"
    order = 172
    prerequisites = ["T20171", "dzackgarza/cas-dsl#30:T20243", "dzackgarza/cas-dsl#30:T20244"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Abelian groups (088-abelian-groups). Role: leaf. Items: `088.abelian-group` (Sage: AbelianGroup), `088.torsion-subgroup` (Sage: torsion_subgroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [088-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/088-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/088-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/088-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 174: T20173
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 1.5h
- [ ] T20173 id = "T20173"
    order = 173
    prerequisites = ["T20171", "dzackgarza/cas-dsl#30:T20245"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Core of sets (002-core-sets). Role: leaf. Items: `002.automorphism-group` (Sage: Permutations), `002.displacement` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py` and `backends/python_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 175: T20174
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 2.25h
- [ ] T20174 id = "T20174"
    order = 174
    prerequisites = ["T20171", "dzackgarza/cas-dsl#30:T20246"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative monoids (021-commutative-monoids). Role: leaf. Items: `021.reduced-quotient` (own algorithm), `021.gcd-lcm` (own algorithm), `021.factorization` (GAP numericalsgps: Factorizations). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_monoids.py` and `backends/gap_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.72: Magmas with two operations (1 of 2); Rings without required unit (1 of 2)
Deliverable: programs with claims for 15 obligations of `069-magmas-with-two-operations` and `nonunital-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/069.hom`; it asks the program for the example (On ℤ with (+,·) the identity is a morphism) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 176: T20175
Paths: contract.pin
Budget: 0.25h
- [ ] T20175 id = "T20175"
    order = 175
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20144"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.72. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.72. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 177: T20176
Paths: backends/*_magmas_with_two_operations.py, leaves.json, audits/069-magmas-with-two-operations.txt, tests/**
Budget: 3h
- [ ] T20176 id = "T20176"
    order = 176
    prerequisites = ["T20175", "dzackgarza/cas-dsl#30:T20250"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas with two operations (069-magmas-with-two-operations), part 1 of 2. Role: leaf. Items: `069.hom` (GAP: IsRingHomomorphism), `069.additive-magma` (own algorithm), `069.multiplicative-magma` (own algorithm), `069.law-subcategories` (GAP: IsAssociative, IsCommutative). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [069-magmas-with-two-operations](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/069-magmas-with-two-operations.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas_with_two_operations.py` and `backends/python_magmas_with_two_operations.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas_with_two_operations.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/069-magmas-with-two-operations.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/069-magmas-with-two-operations.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 178: T20177
Paths: backends/*_magmas_with_two_operations.py, leaves.json, audits/069-magmas-with-two-operations.txt, tests/**
Budget: 3h
- [ ] T20177 id = "T20177"
    order = 177
    prerequisites = ["T20175", "dzackgarza/cas-dsl#30:T20251"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Magmas with two operations (069-magmas-with-two-operations), part 2 of 2. Role: leaf. Items: `069.is-distributive` (own algorithm), `069.opposite` (own algorithm), `069.generated-subobject` (own algorithm), `069.quotient` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [069-magmas-with-two-operations](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/069-magmas-with-two-operations.md) names the domain and the method. Answer the requests of each item in `backends/python_magmas_with_two_operations.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas_with_two_operations.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/069-magmas-with-two-operations.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/069-magmas-with-two-operations.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 179: T20178
Paths: backends/*_nonunital_rings.py, leaves.json, audits/nonunital-rings.txt, tests/**
Budget: 3h
- [ ] T20178 id = "T20178"
    order = 178
    prerequisites = ["T20175", "dzackgarza/cas-dsl#30:T20252"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings without required unit (nonunital-rings), part 1 of 2. Role: leaf. Items: `nonunital-rings.hom` (GAP: IsRingHomomorphism, RingHomomorphismByImages), `nonunital-rings.additive-group` (GAP: AdditiveGroup), `nonunital-rings.multiplicative-semigroup` (own algorithm), `nonunital-rings.to-two-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [nonunital-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/nonunital-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_nonunital_rings.py` and `backends/python_nonunital_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_nonunital_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/nonunital-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/nonunital-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 180: T20179
Paths: backends/*_nonunital_rings.py, leaves.json, audits/nonunital-rings.txt, tests/**
Budget: 2.25h
- [ ] T20179 id = "T20179"
    order = 179
    prerequisites = ["T20175", "dzackgarza/cas-dsl#30:T20252", "dzackgarza/cas-dsl#30:T20253"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings without required unit (nonunital-rings), part 2 of 2. Role: leaf. Items: `nonunital-rings.has-unit` (GAP: One, MultiplicativeNeutralElement), `nonunital-rings.ideal` (GAP: TwoSidedIdealByGenerators, LeftIdealByGenerators, RightIdealByGenerators), `nonunital-rings.quotient` (GAP: NaturalHomomorphismByIdeal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [nonunital-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/nonunital-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_nonunital_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_nonunital_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/nonunital-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/nonunital-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.73: Semirings (1 of 3)
Deliverable: programs with claims for 9 obligations of `019-semirings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/019.hom`; it asks the program for the example (Reduction ℕ→ℤ/3 is a morphism with 5↦2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 181: T20180
Paths: contract.pin
Budget: 0.25h
- [ ] T20180 id = "T20180"
    order = 180
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20147"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.73. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.73. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 182: T20181
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 3h
- [ ] T20181 id = "T20181"
    order = 181
    prerequisites = ["T20180", "dzackgarza/cas-dsl#30:T20256"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semirings (019-semirings), part 1 of 3. Role: leaf. Items: `019.hom` (AbstractAlgebra: hom), `019.additive-monoid` (own algorithm), `019.multiplicative-monoid` (own algorithm), `019.to-two-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/oscar_semirings.py` and `backends/python_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 183: T20182
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 3h
- [ ] T20182 id = "T20182"
    order = 182
    prerequisites = ["T20180", "dzackgarza/cas-dsl#30:T20256", "dzackgarza/cas-dsl#30:T20257", "dzackgarza/cas-dsl#30:T20258"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semirings (019-semirings), part 2 of 3. Role: leaf. Items: `019.naturals` (Sage: NonNegativeIntegerSemiring), `019.subsemiring-generated` (own algorithm), `019.monoid-semiring` (GAP: FreeMagmaRing, GroupRing), `019.matrix-semiring` (Oscar: tropical_semiring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/sage_semirings.py`, `backends/python_semirings.py`, `backends/gap_semirings.py` and `backends/oscar_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 184: T20183
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 0.75h
- [ ] T20183 id = "T20183"
    order = 183
    prerequisites = ["T20180", "dzackgarza/cas-dsl#30:T20258"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semirings (019-semirings), part 3 of 3. Role: leaf. Items: `019.tropical` (Sage: TropicalSemiring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/sage_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.74: Rings (1 of 5)
Deliverable: programs with claims for 12 obligations of `020-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.hom`; it asks the program for the example (ℤ→ℤ/6, n↦n mod 6 is a morphism and sends 7 to 1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 185: T20184
Paths: contract.pin
Budget: 0.25h
- [ ] T20184 id = "T20184"
    order = 184
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20150"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.74. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.74. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 186: T20185
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 3h
- [ ] T20185 id = "T20185"
    order = 185
    prerequisites = ["T20184", "dzackgarza/cas-dsl#30:T20261", "dzackgarza/cas-dsl#30:T20262", "dzackgarza/cas-dsl#30:T20263"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings (020-rings), part 1 of 3. Role: leaf. Items: `020.hom` (Sage: RingHomomorphism_im_gens), `020.centralizer` (GAP: Centralizer, Centre), `020.is-commutative` (Sage: is_commutative), `020.regular-elements` (GAP: IsRegular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 187: T20186
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 3h
- [ ] T20186 id = "T20186"
    order = 186
    prerequisites = ["T20184", "dzackgarza/cas-dsl#30:T20263", "dzackgarza/cas-dsl#30:T20264"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings (020-rings), part 2 of 3. Role: leaf. Items: `020.nilpotent-elements` (AbstractAlgebra: is_nilpotent), `020.idempotents` (Sage: central_orthogonal_idempotents), `020.two-sided-ideal` (Sage: Ideal_nc), `020.two-sided-ideal-arithmetic` (GAP: ProductSpace, Intersection). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rings.py`, `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 188: T20187
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 3h
- [ ] T20187 id = "T20187"
    order = 187
    prerequisites = ["T20184", "dzackgarza/cas-dsl#30:T20264", "dzackgarza/cas-dsl#30:T20265"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings (020-rings), part 3 of 3. Role: leaf. Items: `020.quotient` (Sage: quo, quotient_ring, QuotientRing_nc), `020.product-decomposition` (GAP: DirectSumDecomposition), `020.injective-surjective` (Sage: is_surjective, is_injective), `020.inverse-morphism` (Sage: inverse, is_invertible, lift). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.75: Rings (2 of 5); Commutative rings (1 of 4); Division rings (1 of 2); and 1 more category
Deliverable: programs with claims for 8 obligations of `020-rings`, `019-semirings`, `022-commutative-rings` and `070-division-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.subring-generated`; it asks the program for the example (In ℚ the subring generated by 1/2 contains 3/8) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 189: T20188
Paths: contract.pin
Budget: 0.25h
- [ ] T20188 id = "T20188"
    order = 188
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20155"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.75. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.75. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 190: T20189
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 2.25h
- [ ] T20189 id = "T20189"
    order = 189
    prerequisites = ["T20188", "dzackgarza/cas-dsl#30:T20269"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings (020-rings). Role: leaf. Items: `020.subring-generated` (GAP: Subring, RingWithOneByGenerators, ClosureRing), `020.is-domain` (Sage: Domains), `020.derivation` (Sage: RingDerivationModule, RingDerivation). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py` and `backends/sage_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 191: T20190
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 0.75h
- [ ] T20190 id = "T20190"
    order = 190
    prerequisites = ["T20188", "dzackgarza/cas-dsl#30:T20271"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Semirings (019-semirings). Role: leaf. Items: `019.ring-completion` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/python_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 192: T20191
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 0.75h
- [ ] T20191 id = "T20191"
    order = 191
    prerequisites = ["T20188", "dzackgarza/cas-dsl#30:T20272"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative rings (022-commutative-rings). Role: leaf. Items: `022.to-rings` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 193: T20192
Paths: backends/*_division_rings.py, leaves.json, audits/070-division-rings.txt, tests/**
Budget: 2.25h
- [ ] T20192 id = "T20192"
    order = 192
    prerequisites = ["T20188", "dzackgarza/cas-dsl#30:T20273"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Division rings (070-division-rings). Role: leaf. Items: `070.is-division-ring` (Sage: is_field), `070.hom` (own algorithm), `070.left-and-right-quotients` (GAP: LeftQuotient). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [070-division-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/070-division-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_division_rings.py`, `backends/python_division_rings.py` and `backends/gap_division_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_division_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/070-division-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/070-division-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.76: Fields (1 of 6); The integers and their residue rings (1 of 4); Polynomial rings with chosen variables (1 of 5)
Deliverable: programs with claims for 6 obligations of `023-fields` and `integer-ring`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/023.is-field`; it asks the program for the example (ℤ/5 is a field, ℤ/6 is not) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 194: T20193
Paths: contract.pin
Budget: 0.25h
- [ ] T20193 id = "T20193"
    order = 193
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20158"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.76. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.76. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 195: T20194
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
- [ ] T20194 id = "T20194"
    order = 194
    prerequisites = ["T20193", "dzackgarza/cas-dsl#30:T20276", "dzackgarza/cas-dsl#30:T20277"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields). Role: leaf. Items: `023.is-field` (Sage: is_field), `023.prime-fields` (Sage: prime_subfield, is_prime_field, RationalField), `023.units-and-inverse` (GAP: Inverse), `023.square-classes` (Sage: is_square, sqrt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/gap_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 196: T20195
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 1.5h
- [ ] T20195 id = "T20195"
    order = 195
    prerequisites = ["T20193", "dzackgarza/cas-dsl#30:T20278"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement The integers and their residue rings (integer-ring). Role: leaf. Items: `integer-ring.integers` (Sage: IntegerRing_class), `integer-ring.random-integers` (Sage: random_element, random_element). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.77: Ideals of polynomial rings with a chosen monomial order and Gröbner basis (1 of 5); Eventually periodic sets of integers (1 of 2)
Deliverable: programs with claims for 9 obligations of `groebner-ideals` and `congruence-sets`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/groebner-ideals.matrix-and-block-orders`; it asks the program for the example (Rows (1,1),(0,−1) give degrevlex in two variables) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 197: T20196
Paths: contract.pin
Budget: 0.25h
- [ ] T20196 id = "T20196"
    order = 196
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20161"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.77. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.77. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 198: T20197
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 2.25h
- [ ] T20197 id = "T20197"
    order = 197
    prerequisites = ["T20196", "dzackgarza/cas-dsl#30:T20282"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of polynomial rings with a chosen monomial order and Gröbner basis (groebner-ideals). Role: leaf. Items: `groebner-ideals.matrix-and-block-orders` (Sage: greater_tuple_matrix, greater_tuple_block, sortkey_block, tuple_weight, blocks), `groebner-ideals.leading-term` (Sage: lt, lm, lc), `groebner-ideals.normal-form` (Sage: reduce). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 199: T20198
Paths: backends/*_congruence_sets.py, leaves.json, audits/congruence-sets.txt, tests/**
Budget: 3h
- [ ] T20198 id = "T20198"
    order = 198
    prerequisites = ["T20196", "dzackgarza/cas-dsl#30:T20283"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Eventually periodic sets of integers (congruence-sets), part 1 of 2. Role: leaf. Items: `congruence-sets.progression` (Sage: IntegerRange IntegerRangeFinite IntegerRangeInfinite IntegerRangeFromMiddle), `congruence-sets.normal-form` (own algorithm), `congruence-sets.boolean-operations` (own algorithm), `congruence-sets.enumerate` (Sage: rank __getitem__ cardinality). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [congruence-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/congruence-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_congruence_sets.py` and `backends/python_congruence_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_congruence_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/congruence-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/congruence-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 200: T20199
Paths: backends/*_congruence_sets.py, leaves.json, audits/congruence-sets.txt, tests/**
Budget: 1.5h
- [ ] T20199 id = "T20199"
    order = 199
    prerequisites = ["T20196", "dzackgarza/cas-dsl#30:T20283"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Eventually periodic sets of integers (congruence-sets), part 2 of 2. Role: leaf. Items: `congruence-sets.affine-image` (own algorithm), `congruence-sets.affine-preimage` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [congruence-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/congruence-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_congruence_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_congruence_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/congruence-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/congruence-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.78: Left modules over a ring (1 of 9)
Deliverable: programs with claims for 15 obligations of `025-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.from-action`; it asks the program for the example (Z^2 with Z[i] -> End(Z^2) sending i to (a,b)|->(-b,a) is a Z[i]-module and i(i(a,b)) = -(a,b)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 201: T20200
Paths: contract.pin
Budget: 0.25h
- [ ] T20200 id = "T20200"
    order = 200
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20164"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.78. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.78. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 202: T20201
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20201 id = "T20201"
    order = 201
    prerequisites = ["T20200", "dzackgarza/cas-dsl#30:T20286"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 1 of 4. Role: leaf. Items: `025.from-action` (GAP: LeftAlgebraModule), `025.from-scalar-operation` (own algorithm), `025.right-modules` (own algorithm), `025.regular` (Hecke: regular_module). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/python_modules_r.py` and `backends/oscar_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 203: T20202
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20202 id = "T20202"
    order = 202
    prerequisites = ["T20200", "dzackgarza/cas-dsl#30:T20287", "dzackgarza/cas-dsl#30:T20288"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 2 of 4. Role: leaf. Items: `025.zero-module` (CAP: ZeroObject), `025.integer-modules` (Oscar: hom, sub, quo for finitely generated abelian groups), `025.scalar-action` (AbstractAlgebra: *), `025.element-equality` (Sage: FGP_Module elements over Z). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/oscar_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 204: T20203
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20203 id = "T20203"
    order = 203
    prerequisites = ["T20200", "dzackgarza/cas-dsl#30:T20288", "dzackgarza/cas-dsl#30:T20289"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 3 of 4. Role: leaf. Items: `025.represented-by-regular` (own algorithm), `025.linear-map` (Sage: Modules.ParentMethods.module_morphism), `025.identity` (CAP: IdentityMorphism), `025.homothety` (Oscar: multiplication_morphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_r.py`, `backends/sage_modules_r.py`, `backends/gap_modules_r.py` and `backends/oscar_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 205: T20204
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
- [ ] T20204 id = "T20204"
    order = 204
    prerequisites = ["T20200", "dzackgarza/cas-dsl#30:T20289"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 4 of 4. Role: leaf. Items: `025.compose` (CAP: PreCompose, PostCompose), `025.hom-group` (QPA: HomOverAlgebra), `025.hom-module` (CAP: InternalHom). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.79: Left modules over a ring (2 of 9)
Deliverable: programs with claims for 10 obligations of `025-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.endomorphism-ring`; it asks the program for the example (End_Z(Z/n)=Z/n and End_Z(Q)=Q) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 206: T20205
Paths: contract.pin
Budget: 0.25h
- [ ] T20205 id = "T20205"
    order = 205
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20167"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.79. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.79. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 207: T20206
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20206 id = "T20206"
    order = 206
    prerequisites = ["T20205", "dzackgarza/cas-dsl#30:T20292", "dzackgarza/cas-dsl#30:T20293"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 1 of 3. Role: leaf. Items: `025.endomorphism-ring` (Sage: Module.endomorphism_ring in sage.modules.module), `025.product` (CAP: DirectProduct), `025.equalizer` (CAP: Equalizer), `025.quotient` (Sage: FGP_Module). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_modules_r.py` and `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 208: T20207
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20207 id = "T20207"
    order = 207
    prerequisites = ["T20205", "dzackgarza/cas-dsl#30:T20295", "dzackgarza/cas-dsl#30:T20296"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 2 of 3. Role: leaf. Items: `025.snake-lemma` (Macaulay2: connectingMap), `025.solve-or-refute` (Oscar: represents_element, in), `025.choose-solution` (CAP: Lift), `025.free` (Sage: CombinatorialFreeModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/macaulay2_modules_r.py`, `backends/oscar_modules_r.py`, `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 209: T20208
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 1.5h
- [ ] T20208 id = "T20208"
    order = 208
    prerequisites = ["T20205", "dzackgarza/cas-dsl#30:T20296"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 3 of 3. Role: leaf. Items: `025.free-forgetful-adjunction` (CAP: CoverByFreeModule for a finite generating set), `025.canonical-presentation` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.80: Left modules over a ring (3 of 9); Submodules and monomorphisms (1 of 4)
Deliverable: programs with claims for 8 obligations of `025-modules-r` and `028-subobjects-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.direct-sum`; it asks the program for the example (sum_N Z is countable) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 210: T20209
Paths: contract.pin
Budget: 0.25h
- [ ] T20209 id = "T20209"
    order = 209
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20170"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.80. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.80. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 211: T20210
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20210 id = "T20210"
    order = 210
    prerequisites = ["T20209", "dzackgarza/cas-dsl#30:T20299", "dzackgarza/cas-dsl#30:T20300", "dzackgarza/cas-dsl#30:T20301"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 1 of 2. Role: leaf. Items: `025.direct-sum` (QPA: DirectSumOfQPAModules), `025.split-sequence` (Sage: split), `025.free-to-functions` (own algorithm), `025.balanced-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/sage_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 212: T20211
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
- [ ] T20211 id = "T20211"
    order = 211
    prerequisites = ["T20209", "dzackgarza/cas-dsl#30:T20301", "dzackgarza/cas-dsl#30:T20302"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 2 of 2. Role: leaf. Items: `025.restriction-of-scalars` (GAP: ModuleByRestriction), `025.torsion` (Sage: invariants of FGP modules over Z), `025.is-projective` (QPA: IsProjectiveModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 213: T20212
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 0.75h
- [ ] T20212 id = "T20212"
    order = 212
    prerequisites = ["T20209", "dzackgarza/cas-dsl#30:T20304"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Submodules and monomorphisms (028-subobjects-modules-r). Role: leaf. Items: `028.submodule` (GAP: SubAlgebraModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.81: Left modules over a ring (4 of 9)
Deliverable: programs with claims for 7 obligations of `025-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.from-generators-relations`; it asks the program for the example (<a,b | 2a, 3b> over Z has an element of order 6 and is cyclic) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 214: T20213
Paths: contract.pin
Budget: 0.25h
- [ ] T20213 id = "T20213"
    order = 213
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20172"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.81. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.81. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 215: T20214
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20214 id = "T20214"
    order = 214
    prerequisites = ["T20213", "dzackgarza/cas-dsl#30:T20307", "dzackgarza/cas-dsl#30:T20308"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 1 of 2. Role: leaf. Items: `025.from-generators-relations` (Sage: FGP_Module over Z), `025.map-from-generators` (Sage: FGP_Module elements over Z), `025.map-equality` (CAP: IsCongruentForMorphisms), `025.tensor` (CAP: TensorProductOnObjects). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_modules_r.py` and `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 216: T20215
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
- [ ] T20215 id = "T20215"
    order = 215
    prerequisites = ["T20213", "dzackgarza/cas-dsl#30:T20308", "dzackgarza/cas-dsl#30:T20309"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r), part 2 of 2. Role: leaf. Items: `025.tensor-hom-adjunction` (CAP: TensorProductToInternalHomLeftAdjunctMorphism, EvaluationMorphism), `025.tensor-monoidal` (CAP: AssociatorLeftToRight, LeftUnitor, Braiding), `025.double-dual` (QPA: FromIdentityToDoubleStarHomomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.82: Ideals of a ring R (1 of 5); Commutative rings (2 of 4)
Deliverable: programs with claims for 11 obligations of `047-ideals-r` and `022-commutative-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/047.ideal`; it asks the program for the example (The ideals of ℤ/12 form the divisor lattice of 12 with 6 elements) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 217: T20216
Paths: contract.pin
Budget: 0.25h
- [ ] T20216 id = "T20216"
    order = 216
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20175"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.82. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.82. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 218: T20217
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 3h
- [ ] T20217 id = "T20217"
    order = 217
    prerequisites = ["T20216", "dzackgarza/cas-dsl#30:T20313", "dzackgarza/cas-dsl#30:T20314"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of a ring R (047-ideals-r), part 1 of 2. Role: leaf. Items: `047.ideal` (Sage: Ideal_generic, ideal), `047.membership` (Sage: reduce), `047.sum` (Oscar: +), `047.extension-contraction` (Sage: pushforward, inverse_image, apply_morphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_ideals_r.py` and `backends/oscar_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 219: T20218
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 1.5h
- [ ] T20218 id = "T20218"
    order = 218
    prerequisites = ["T20216", "dzackgarza/cas-dsl#30:T20314", "dzackgarza/cas-dsl#30:T20315"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of a ring R (047-ideals-r), part 2 of 2. Role: leaf. Items: `047.annihilator` (Singular: quotient), `047.is-finitely-generated` (Sage: gens). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/singular_ideals_r.py` and `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 220: T20219
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 3h
- [ ] T20219 id = "T20219"
    order = 219
    prerequisites = ["T20216", "dzackgarza/cas-dsl#30:T20317"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative rings (022-commutative-rings), part 1 of 2. Role: leaf. Items: `022.divides` (Sage: divides), `022.square-root` (Sage: is_square, sqrt, nth_root), `022.roots-of-unity` (Sage: zeta, zeta_order), `022.localization` (Sage: Localization, localization). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 221: T20220
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 0.75h
- [ ] T20220 id = "T20220"
    order = 220
    prerequisites = ["T20216", "dzackgarza/cas-dsl#30:T20318"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative rings (022-commutative-rings), part 2 of 2. Role: leaf. Items: `022.integral-element` (Sage: is_integral). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.83: Left modules over a ring (5 of 9); Modules over varying rings (1 of 3); Linear maps as objects (1 of 3); and 1 more category
Deliverable: programs with claims for 5 obligations of `047-ideals-r`, `026-modules-total` and `027-arrows-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/047.is-principal`; it asks the program for the example ((4,6)⊂ℤ is principal) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 222: T20221
Paths: contract.pin
Budget: 0.25h
- [ ] T20221 id = "T20221"
    order = 221
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20179"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.83. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.83. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 223: T20222
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 0.75h
- [ ] T20222 id = "T20222"
    order = 222
    prerequisites = ["T20221", "dzackgarza/cas-dsl#30:T20322"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of a ring R (047-ideals-r). Role: leaf. Items: `047.is-principal` (Sage: is_principal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 224: T20223
Paths: backends/*_modules_total.py, leaves.json, audits/026-modules-total.txt, tests/**
Budget: 0.75h
- [ ] T20223 id = "T20223"
    order = 223
    prerequisites = ["T20221", "dzackgarza/cas-dsl#30:T20323"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules over varying rings (026-modules-total). Role: leaf. Items: `026.semilinear-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [026-modules-total](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/026-modules-total.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_total.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_total.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/026-modules-total.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/026-modules-total.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 225: T20224
Paths: backends/*_arrows_modules_r.py, leaves.json, audits/027-arrows-modules-r.txt, tests/**
Budget: 2.25h
- [ ] T20224 id = "T20224"
    order = 224
    prerequisites = ["T20221", "dzackgarza/cas-dsl#30:T20326"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Linear maps as objects (027-arrows-modules-r). Role: leaf. Items: `027.square` (CAP: IsCongruentForMorphisms on the two composites), `027.domain` (CAP: Source), `027.codomain` (CAP: Range). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [027-arrows-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/027-arrows-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_arrows_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/027-arrows-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/027-arrows-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.84: Modules with a chosen generating family (1 of 2); Modules with a chosen finite generating family (1 of 3); Fields (2 of 6); and 1 more category
Deliverable: programs with claims for 9 obligations of `051-free-cover-indexed`, `020-rings` and `023-fields`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/051.from-generators`; it asks the program for the example (over ℤ the family (2,3) in ℤ is an object with S = {1,2}, although ℤ has rank 1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 226: T20225
Paths: contract.pin
Budget: 0.25h
- [ ] T20225 id = "T20225"
    order = 225
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20183"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.84. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.84. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 227: T20226
Paths: backends/*_free_cover_indexed.py, leaves.json, audits/051-free-cover-indexed.txt, tests/**
Budget: 3h
- [ ] T20226 id = "T20226"
    order = 226
    prerequisites = ["T20225", "dzackgarza/cas-dsl#30:T20331"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen generating family (051-free-cover-indexed), part 1 of 2. Role: leaf. Items: `051.from-generators` (Sage: cover), `051.generators` (Sage: gens), `051.forget-to-modules` (own algorithm), `051.fibre-is-poset` (Sage: is_submodule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [051-free-cover-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/051-free-cover-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_free_cover_indexed.py` and `backends/python_free_cover_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/051-free-cover-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/051-free-cover-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 228: T20227
Paths: backends/*_free_cover_indexed.py, leaves.json, audits/051-free-cover-indexed.txt, tests/**
Budget: 1.5h
- [ ] T20227 id = "T20227"
    order = 227
    prerequisites = ["T20225", "dzackgarza/cas-dsl#30:T20333"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen generating family (051-free-cover-indexed), part 2 of 2. Role: leaf. Items: `051.compatible-lifts` (Sage: lift), `051.schanuel` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [051-free-cover-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/051-free-cover-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_free_cover_indexed.py` and `backends/python_free_cover_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/051-free-cover-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/051-free-cover-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 229: T20228
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 0.75h
- [ ] T20228 id = "T20228"
    order = 228
    prerequisites = ["T20225", "dzackgarza/cas-dsl#30:T20335"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rings (020-rings). Role: leaf. Items: `020.endomorphism-ring` (GAP: AutomorphismGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 230: T20229
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 1.5h
- [ ] T20229 id = "T20229"
    order = 229
    prerequisites = ["T20225", "dzackgarza/cas-dsl#30:T20336"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields). Role: leaf. Items: `023.integers-in-fractions` (Sage: FractionFieldEmbeddingSection), `023.finite-presentation` (Singular: ring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/singular_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.85: Abelian groups (2 of 4); Ideals with a chosen generating family (1 of 3); Ideals of polynomial rings with a chosen monomial order and Gröbner basis (2 of 5)
Deliverable: programs with claims for 6 obligations of `088-abelian-groups`, `generated-ideals` and `groebner-ideals`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/088.to-modules`; it asks the program for the example (tensor, Hom, exactness of 025 apply) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 231: T20230
Paths: contract.pin
Budget: 0.25h
- [ ] T20230 id = "T20230"
    order = 230
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20187"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.85. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.85. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 232: T20231
Paths: backends/*_abelian_groups.py, leaves.json, audits/088-abelian-groups.txt, tests/**
Budget: 0.75h
- [ ] T20231 id = "T20231"
    order = 231
    prerequisites = ["T20230", "dzackgarza/cas-dsl#30:T20339"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Abelian groups (088-abelian-groups). Role: leaf. Items: `088.to-modules` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [088-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/088-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/python_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_abelian_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/088-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/088-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 233: T20232
Paths: backends/*_generated_ideals.py, leaves.json, audits/generated-ideals.txt, tests/**
Budget: 2.25h
- [ ] T20232 id = "T20232"
    order = 232
    prerequisites = ["T20230", "dzackgarza/cas-dsl#30:T20340"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals with a chosen generating family (generated-ideals). Role: leaf. Items: `generated-ideals.from-family` (Sage: ideal), `generated-ideals.forget-generators` (own algorithm), `generated-ideals.principal-generator` (Sage: gens_reduced, gen). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [generated-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/generated-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_generated_ideals.py` and `backends/python_generated_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_generated_ideals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/generated-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/generated-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 234: T20233
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 1.5h
- [ ] T20233 id = "T20233"
    order = 233
    prerequisites = ["T20230", "dzackgarza/cas-dsl#30:T20341"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of polynomial rings with a chosen monomial order and Gröbner basis (groebner-ideals). Role: leaf. Items: `groebner-ideals.initial-ideal` (Singular: lead), `groebner-ideals.groebner-basis` (Sage: groebner_basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/singular_groebner_ideals.py` and `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.86: Modules with a chosen basis (1 of 2); Modules with a chosen finite ordered basis (1 of 2)
Deliverable: programs with claims for 3 obligations of `053-based-module-indexed` and `054-based-module`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/053.to-free-cover`; it asks the program for the example (the basis (1) of ℤ is a cover with relations 0) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 235: T20234
Paths: contract.pin
Budget: 0.25h
- [ ] T20234 id = "T20234"
    order = 234
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20190"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.86. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.86. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 236: T20235
Paths: backends/*_based_module_indexed.py, leaves.json, audits/053-based-module-indexed.txt, tests/**
Budget: 1.5h
- [ ] T20235 id = "T20235"
    order = 235
    prerequisites = ["T20234", "dzackgarza/cas-dsl#30:T20344", "dzackgarza/cas-dsl#30:T20347"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen basis (053-based-module-indexed). Role: leaf. Items: `053.to-free-cover` (own algorithm), `053.extend-to-basis` (Sage: complement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [053-based-module-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/053-based-module-indexed.md) names the domain and the method. Answer the requests of each item in `backends/python_based_module_indexed.py` and `backends/sage_based_module_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_module_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/053-based-module-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/053-based-module-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 237: T20236
Paths: backends/*_based_module.py, leaves.json, audits/054-based-module.txt, tests/**
Budget: 0.75h
- [ ] T20236 id = "T20236"
    order = 236
    prerequisites = ["T20234", "dzackgarza/cas-dsl#30:T20349"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen finite ordered basis (054-based-module). Role: leaf. Items: `054.basis-torsor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [054-based-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/054-based-module.md) names the domain and the method. Answer the requests of each item in `backends/python_based_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/054-based-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/054-based-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.87: Based modules with all linear maps (1 of 2); Matrices over a ring R (1 of 6)
Deliverable: programs with claims for 8 obligations of `055-coord-indexed` and `matrices-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/055.triangular-map`; it asks the program for the example (x^n ↦ (x+1)^n is an automorphism of ℤ[x]) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 238: T20237
Paths: contract.pin
Budget: 0.25h
- [ ] T20237 id = "T20237"
    order = 237
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20193"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.87. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.87. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 239: T20238
Paths: backends/*_coord_indexed.py, leaves.json, audits/055-coord-indexed.txt, tests/**
Budget: 1.5h
- [ ] T20238 id = "T20238"
    order = 238
    prerequisites = ["T20237", "dzackgarza/cas-dsl#30:T20353"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Based modules with all linear maps (055-coord-indexed). Role: leaf. Items: `055.triangular-map` (Sage: TriangularModuleMorphism), `055.echelon-family` (Sage: echelon_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [055-coord-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/055-coord-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_coord_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_coord_indexed.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/055-coord-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/055-coord-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 240: T20239
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 3h
- [ ] T20239 id = "T20239"
    order = 239
    prerequisites = ["T20237", "dzackgarza/cas-dsl#30:T20354", "dzackgarza/cas-dsl#30:T20355"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Matrices over a ring R (matrices-r), part 1 of 2. Role: leaf. Items: `matrices-r.matrix` (Sage: matrix), `matrices-r.composition` (AbstractAlgebra: mul!), `matrices-r.to-modules` (Sage: linear_transformation), `matrices-r.biproduct` (Sage: block_matrix). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py` and `backends/oscar_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 241: T20240
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 1.5h
- [ ] T20240 id = "T20240"
    order = 240
    prerequisites = ["T20237", "dzackgarza/cas-dsl#30:T20355", "dzackgarza/cas-dsl#30:T20357"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Matrices over a ring R (matrices-r), part 2 of 2. Role: leaf. Items: `matrices-r.transpose` (Sage: transpose), `matrices-r.determinant` (Sage: det). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.88: Matrices over a ring R (2 of 6); Free modules (1 of 3); Modules with a chosen basis (2 of 2); and 1 more category
Deliverable: programs with claims for 7 obligations of `matrices-r` and `057-free-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/matrices-r.row-echelon`; it asks the program for the example ([[1,2],[3,4]] over ℚ has E = 1_2, P = A⁻¹) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 242: T20241
Paths: contract.pin
Budget: 0.25h
- [ ] T20241 id = "T20241"
    order = 241
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20196"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.88. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.88. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 243: T20242
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 2.25h
- [ ] T20242 id = "T20242"
    order = 242
    prerequisites = ["T20241", "dzackgarza/cas-dsl#30:T20361"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Matrices over a ring R (matrices-r). Role: leaf. Items: `matrices-r.row-echelon` (Sage: echelon_form), `matrices-r.hermite-form` (Sage: hermite_form), `matrices-r.smith-form` (Sage: smith_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 244: T20243
Paths: backends/*_free_modules.py, leaves.json, audits/057-free-modules.txt, tests/**
Budget: 3h
- [ ] T20243 id = "T20243"
    order = 243
    prerequisites = ["T20241", "dzackgarza/cas-dsl#30:T20363", "dzackgarza/cas-dsl#30:T20364"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Free modules (057-free-modules). Role: leaf. Items: `057.free` (Hecke: is_free), `057.submodules-over-pid` (PARI/GP 2.15.4: mathnf (built-in help ?mathnf)), `057.projective-torsion-free` (Macaulay2: isFreeModule), `057.choose-basis` (Hecke: basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [057-free-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/057-free-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_free_modules.py`, `backends/pari_free_modules.py` and `backends/macaulay2_free_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/057-free-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/057-free-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.89: Finitely generated modules (1 of 3); Cyclic modules (1 of 2); Modules with a chosen finite generating family (2 of 3); and 1 more category
Deliverable: programs with claims for 8 obligations of `058-finitely-generated-modules`, `085-cyclic-modules` and `052-free-cover`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/058.choose-cover`; it asks the program for the example (ℤ/6 with the choice 1̄, or with the choice (2̄,3̄)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 245: T20244
Paths: contract.pin
Budget: 0.25h
- [ ] T20244 id = "T20244"
    order = 244
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20200"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.89. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.89. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 246: T20245
Paths: backends/*_finitely_generated_modules.py, leaves.json, audits/058-finitely-generated-modules.txt, tests/**
Budget: 3h
- [ ] T20245 id = "T20245"
    order = 245
    prerequisites = ["T20244", "dzackgarza/cas-dsl#30:T20369", "dzackgarza/cas-dsl#30:T20370"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finitely generated modules (058-finitely-generated-modules), part 1 of 2. Role: leaf. Items: `058.choose-cover` (Sage: gens), `058.noetherian` (Sage: intersection), `058.minimal-number-of-generators` (GAP: RankPGroup), `058.structure-theorem` (Sage: invariants). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [058-finitely-generated-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/058-finitely-generated-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finitely_generated_modules.py` and `backends/gap_finitely_generated_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_generated_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/058-finitely-generated-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/058-finitely-generated-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 247: T20246
Paths: backends/*_finitely_generated_modules.py, leaves.json, audits/058-finitely-generated-modules.txt, tests/**
Budget: 0.75h
- [ ] T20246 id = "T20246"
    order = 246
    prerequisites = ["T20244", "dzackgarza/cas-dsl#30:T20370"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finitely generated modules (058-finitely-generated-modules), part 2 of 2. Role: leaf. Items: `058.divisors-conversion` (GAP: AbelianInvariantsOfList). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [058-finitely-generated-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/058-finitely-generated-modules.md) names the domain and the method. Answer the requests of each item in `backends/gap_finitely_generated_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_generated_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/058-finitely-generated-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/058-finitely-generated-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 248: T20247
Paths: backends/*_cyclic_modules.py, leaves.json, audits/085-cyclic-modules.txt, tests/**
Budget: 1.5h
- [ ] T20247 id = "T20247"
    order = 247
    prerequisites = ["T20244", "dzackgarza/cas-dsl#30:T20372", "dzackgarza/cas-dsl#30:T20373"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Cyclic modules (085-cyclic-modules). Role: leaf. Items: `085.cyclic` (GAP: IsCyclic), `085.chinese-remainder` (GAP: ChineseRem). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [085-cyclic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/085-cyclic-modules.md) names the domain and the method. Answer the requests of each item in `backends/gap_cyclic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cyclic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/085-cyclic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/085-cyclic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 249: T20248
Paths: backends/*_free_cover.py, leaves.json, audits/052-free-cover.txt, tests/**
Budget: 0.75h
- [ ] T20248 id = "T20248"
    order = 248
    prerequisites = ["T20244", "dzackgarza/cas-dsl#30:T20374"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen finite generating family (052-free-cover). Role: leaf. Items: `052.minimal-cover` (Singular 4.3.2: prune (kernel command)). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [052-free-cover](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/052-free-cover.md) names the domain and the method. Answer the requests of each item in `backends/singular_free_cover.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/052-free-cover.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/052-free-cover.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.90: Finite free modules (1 of 2); Modules with a chosen finite ordered basis and all linear maps (1 of 2); Matrices over a ring R (3 of 6); and 2 more categories
Deliverable: programs with claims for 1 obligation of `059-finite-rank-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/059.finite-free`; it asks the program for the example (Hom_ℤ(ℤ²,ℤ) is finite free) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 250: T20249
Paths: contract.pin
Budget: 0.25h
- [ ] T20249 id = "T20249"
    order = 249
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20202"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.90. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.90. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 251: T20250
Paths: backends/*_finite_rank_modules.py, leaves.json, audits/059-finite-rank-modules.txt, tests/**
Budget: 0.75h
- [ ] T20250 id = "T20250"
    order = 250
    prerequisites = ["T20249", "dzackgarza/cas-dsl#30:T20378"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finite free modules (059-finite-rank-modules). Role: leaf. Items: `059.finite-free` (Hecke: is_free). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [059-finite-rank-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/059-finite-rank-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finite_rank_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_rank_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/059-finite-rank-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/059-finite-rank-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.91: Finitely generated abelian groups (1 of 2); Abelian groups with chosen cyclic decomposition (1 of 3); Fields (3 of 6); and 2 more categories
Deliverable: programs with claims for 15 obligations of `fg-abelian-groups`, `decomposed-abelian-groups`, `023-fields` and `groebner-ideals`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/fg-abelian-groups.structure`; it asks the program for the example (ℤ²/⟨(2,0),(0,3)⟩≅ℤ/6) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 252: T20251
Paths: contract.pin
Budget: 0.25h
- [ ] T20251 id = "T20251"
    order = 251
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20207"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.91. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.91. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 253: T20252
Paths: backends/*_fg_abelian_groups.py, leaves.json, audits/fg-abelian-groups.txt, tests/**
Budget: 2.25h
- [ ] T20252 id = "T20252"
    order = 252
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20390"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finitely generated abelian groups (fg-abelian-groups). Role: leaf. Items: `fg-abelian-groups.structure` (Sage: AdditiveAbelianGroup), `fg-abelian-groups.invariants` (Sage: invariants, elementary_divisors), `fg-abelian-groups.isomorphism-decision` (Sage: is_isomorphic). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [fg-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/fg-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_fg_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fg_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/fg-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/fg-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 254: T20253
Paths: backends/*_decomposed_abelian_groups.py, leaves.json, audits/decomposed-abelian-groups.txt, tests/**
Budget: 3h
- [ ] T20253 id = "T20253"
    order = 253
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20391"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Abelian groups with chosen cyclic decomposition (decomposed-abelian-groups), part 1 of 2. Role: leaf. Items: `decomposed-abelian-groups.decomposition` (Sage: AbelianGroup), `decomposed-abelian-groups.exponent-vector` (Sage: exponents), `decomposed-abelian-groups.values-map` (Sage: AbelianGroupWithValues), `decomposed-abelian-groups.matrix-of-homomorphism` (Sage: kernel, image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [decomposed-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/decomposed-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_decomposed_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_decomposed_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/decomposed-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/decomposed-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 255: T20254
Paths: backends/*_decomposed_abelian_groups.py, leaves.json, audits/decomposed-abelian-groups.txt, tests/**
Budget: 1.5h
- [ ] T20254 id = "T20254"
    order = 254
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20391", "dzackgarza/cas-dsl#30:T20392"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Abelian groups with chosen cyclic decomposition (decomposed-abelian-groups), part 2 of 2. Role: leaf. Items: `decomposed-abelian-groups.canonical-decompositions` (Sage: basis_from_generators), `decomposed-abelian-groups.subgroup-as-lattice` (Sage: AbelianGroup_subgroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [decomposed-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/decomposed-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_decomposed_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_decomposed_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/decomposed-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/decomposed-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 256: T20255
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
- [ ] T20255 id = "T20255"
    order = 255
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20393"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields), part 1 of 2. Role: leaf. Items: `023.extension-degree` (Sage: degree_over, relative_degree, is_finite_over, absolute_degree), `023.algebraic-element` (Sage: minpoly), `023.embeddings` (Sage: embeddings), `023.real-and-complex-fields` (Sage: AA, RealIntervalField). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 257: T20256
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 0.75h
- [ ] T20256 id = "T20256"
    order = 256
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20393"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields), part 2 of 2. Role: leaf. Items: `023.square-root-branches` (Sage: sqrt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 258: T20257
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 0.75h
- [ ] T20257 id = "T20257"
    order = 257
    prerequisites = ["T20251", "dzackgarza/cas-dsl#30:T20395"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of polynomial rings with a chosen monomial order and Gröbner basis (groebner-ideals). Role: leaf. Items: `groebner-ideals.standard-monomials` (Sage: normal_basis, vector_space_dimension). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.92: Polynomial rings with chosen variables (2 of 5)
Deliverable: programs with claims for 4 obligations of `polynomial-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/polynomial-rings.coefficients`; it asks the program for the example (3x²y−5: over ℤ support {(2,1),(0,0)}, 2 terms, constant coefficient −5) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 259: T20258
Paths: contract.pin
Budget: 0.25h
- [ ] T20258 id = "T20258"
    order = 258
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20209"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.92. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.92. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 260: T20259
Paths: backends/*_polynomial_rings.py, leaves.json, audits/polynomial-rings.txt, tests/**
Budget: 3h
- [ ] T20259 id = "T20259"
    order = 259
    prerequisites = ["T20258", "dzackgarza/cas-dsl#30:T20398"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Polynomial rings with chosen variables (polynomial-rings). Role: leaf. Items: `polynomial-rings.coefficients` (Sage: coefficients, monomials, exponents, constant_coefficient, monomial_coefficient …), `polynomial-rings.degree` (Sage: degree, weighted_degree), `polynomial-rings.leading-coefficient` (Sage: leading_coefficient, is_monic, monic, leading_support, trailing_support), `polynomial-rings.division-by-monic` (Sage: quo_rem, pseudo_quo_rem). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [polynomial-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/polynomial-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_polynomial_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_polynomial_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/polynomial-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/polynomial-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.93: Modules up to isomorphism and their invariants (1 of 3)
Deliverable: programs with claims for 7 obligations of `030-core-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/030.isomorphism`; it asks the program for the example (Z/6->Z/2+Z/3, 1|->(1,1)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 261: T20260
Paths: contract.pin
Budget: 0.25h
- [ ] T20260 id = "T20260"
    order = 260
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20211"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.93. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.93. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 262: T20261
Paths: backends/*_core_modules_r.py, leaves.json, audits/030-core-modules-r.txt, tests/**
Budget: 3h
- [ ] T20261 id = "T20261"
    order = 261
    prerequisites = ["T20260", "dzackgarza/cas-dsl#30:T20401", "dzackgarza/cas-dsl#30:T20402"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules up to isomorphism and their invariants (030-core-modules-r), part 1 of 2. Role: leaf. Items: `030.isomorphism` (QPA: IsomorphismOfModules), `030.isomorphism-decision` (GAP: MTX.Isomorphism, MTX.IsEquivalent), `030.choose-isomorphism` (QPA: IsomorphismOfModules), `030.action-by-functors` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [030-core-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/030-core-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_core_modules_r.py` and `backends/python_core_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/030-core-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/030-core-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 263: T20262
Paths: backends/*_core_modules_r.py, leaves.json, audits/030-core-modules-r.txt, tests/**
Budget: 2.25h
- [ ] T20262 id = "T20262"
    order = 262
    prerequisites = ["T20260", "dzackgarza/cas-dsl#30:T20402", "dzackgarza/cas-dsl#30:T20403"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules up to isomorphism and their invariants (030-core-modules-r), part 2 of 2. Role: leaf. Items: `030.rank` (Oscar: rank), `030.number-of-generators` (Sage: ngens after Smith form over Z), `030.fitting-ideal` (Singular: fitting). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [030-core-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/030-core-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_core_modules_r.py`, `backends/sage_core_modules_r.py` and `backends/singular_core_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/030-core-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/030-core-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.94: Submodules and monomorphisms (2 of 4)
Deliverable: programs with claims for 4 obligations of `028-subobjects-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/028.bottom-top`; it asks the program for the example (Sub(M) has one element iff M=0) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 264: T20263
Paths: contract.pin
Budget: 0.25h
- [ ] T20263 id = "T20263"
    order = 263
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20213"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.94. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.94. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 265: T20264
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 3h
- [ ] T20264 id = "T20264"
    order = 264
    prerequisites = ["T20263", "dzackgarza/cas-dsl#30:T20406", "dzackgarza/cas-dsl#30:T20407"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Submodules and monomorphisms (028-subobjects-modules-r). Role: leaf. Items: `028.membership` (Oscar: in, represents_element), `028.order` (CAP: IsDominating), `028.bottom-top` (own algorithm), `028.lattice` (GAP: MTX.BasesSubmodules). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_modules_r.py`, `backends/gap_subobjects_modules_r.py` and `backends/python_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.95: Ideals of a ring R (4 of 5); Submodules and monomorphisms (3 of 4); Quotient modules and epimorphisms (1 of 3)
Deliverable: programs with claims for 6 obligations of `047-ideals-r`, `028-subobjects-modules-r` and `048-quotients-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/047.product`; it asks the program for the example ((2,x)(3,x)=(6,x) in ℤ[x]) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 266: T20265
Paths: contract.pin
Budget: 0.25h
- [ ] T20265 id = "T20265"
    order = 265
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20217"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.95. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.95. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 267: T20266
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 3h
- [ ] T20266 id = "T20266"
    order = 266
    prerequisites = ["T20265", "dzackgarza/cas-dsl#30:T20413", "dzackgarza/cas-dsl#30:T20414"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of a ring R (047-ideals-r). Role: leaf. Items: `047.product` (Singular: mult), `047.radical` (Sage: radical, radical), `047.is-prime` (Sage: is_prime), `047.is-maximal` (Sage: is_maximal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/singular_ideals_r.py` and `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 268: T20267
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 0.75h
- [ ] T20267 id = "T20267"
    order = 267
    prerequisites = ["T20265", "dzackgarza/cas-dsl#30:T20415"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Submodules and monomorphisms (028-subobjects-modules-r). Role: leaf. Items: `028.product-with-ideal` (Oscar: *). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 269: T20268
Paths: backends/*_quotients_modules_r.py, leaves.json, audits/048-quotients-modules-r.txt, tests/**
Budget: 0.75h
- [ ] T20268 id = "T20268"
    order = 268
    prerequisites = ["T20265", "dzackgarza/cas-dsl#30:T20416"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quotient modules and epimorphisms (048-quotients-modules-r). Role: leaf. Items: `048.quotient` (CAP: IsEpimorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [048-quotients-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/048-quotients-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/048-quotients-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/048-quotients-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.96: Submodules up to isomorphism of pairs (1 of 2); Left modules over a ring (6 of 9); Finitely presented modules (1 of 2); and 2 more categories
Deliverable: programs with claims for 7 obligations of `029-core-subobjects-modules-r`, `025-modules-r` and `finitely-presented-modules-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/029.isomorphism`; it asks the program for the example (The swap carries Z x 0 to 0 x Z in Z^2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 270: T20269
Paths: contract.pin
Budget: 0.25h
- [ ] T20269 id = "T20269"
    order = 269
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20221"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.96. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.96. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 271: T20270
Paths: backends/*_core_subobjects_modules_r.py, leaves.json, audits/029-core-subobjects-modules-r.txt, tests/**
Budget: 0.75h
- [ ] T20270 id = "T20270"
    order = 270
    prerequisites = ["T20269", "dzackgarza/cas-dsl#30:T20422"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Submodules up to isomorphism of pairs (029-core-subobjects-modules-r). Role: leaf. Items: `029.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [029-core-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/029-core-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/029-core-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/029-core-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 272: T20271
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
- [ ] T20271 id = "T20271"
    order = 271
    prerequisites = ["T20269", "dzackgarza/cas-dsl#30:T20425"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Left modules over a ring (025-modules-r). Role: leaf. Items: `025.simple` (GAP: MTX.IsIrreducible), `025.composition-series` (GAP: MTX.BasesCompositionSeries, MTX.CompositionFactors), `025.length` (Oscar: length), `025.coherent` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/oscar_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 273: T20272
Paths: backends/*_finitely_presented_modules_r.py, leaves.json, audits/finitely-presented-modules-r.txt, tests/**
Budget: 1.5h
- [ ] T20272 id = "T20272"
    order = 272
    prerequisites = ["T20269", "dzackgarza/cas-dsl#30:T20427", "dzackgarza/cas-dsl#30:T20428"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finitely presented modules (finitely-presented-modules-r). Role: leaf. Items: `finitely-presented-modules-r.with-presentation` (Oscar: present_as_cokernel, presentation), `finitely-presented-modules-r.inclusion` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finitely-presented-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finitely-presented-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finitely_presented_modules_r.py` and `backends/python_finitely_presented_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_presented_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finitely-presented-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finitely-presented-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.97: Modules with a chosen element (1 of 2); Vector spaces over a division ring (1 of 2)
Deliverable: programs with claims for 1 obligation of `vector-spaces-k`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/vector-spaces-k.basis-exists`; it asks the program for the example ((1,1),(1,2) in Q^2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 274: T20273
Paths: contract.pin
Budget: 0.25h
- [ ] T20273 id = "T20273"
    order = 273
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20223"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.97. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.97. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 275: T20274
Paths: backends/*_vector_spaces_k.py, leaves.json, audits/vector-spaces-k.txt, tests/**
Budget: 0.75h
- [ ] T20274 id = "T20274"
    order = 274
    prerequisites = ["T20273", "dzackgarza/cas-dsl#30:T20433"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Vector spaces over a division ring (vector-spaces-k). Role: leaf. Items: `vector-spaces-k.basis-exists` (Sage: vector space basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [vector-spaces-k](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/vector-spaces-k.md) names the domain and the method. Answer the requests of each item in `backends/sage_vector_spaces_k.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_vector_spaces_k.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/vector-spaces-k.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/vector-spaces-k.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.98: Modules with a chosen finite presentation (1 of 2); Finitely generated modules (2 of 3); Commutative rings (3 of 4)
Deliverable: programs with claims for 5 obligations of `presentations-r` and `022-commutative-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/presentations-r.presentation`; it asks the program for the example (d = [6] presents ℤ/6) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 276: T20275
Paths: contract.pin
Budget: 0.25h
- [ ] T20275 id = "T20275"
    order = 275
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20226"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.98. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.98. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 277: T20276
Paths: backends/*_presentations_r.py, leaves.json, audits/presentations-r.txt, tests/**
Budget: 2.25h
- [ ] T20276 id = "T20276"
    order = 276
    prerequisites = ["T20275", "dzackgarza/cas-dsl#30:T20437", "dzackgarza/cas-dsl#30:T20440"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with a chosen finite presentation (presentations-r). Role: leaf. Items: `presentations-r.presentation` (Sage: FGP_Module), `presentations-r.to-modules` (CAP: LeftPresentations), `presentations-r.tietze-moves` (CAP: LessGeneratorsTransformationTripleLeft). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presentations-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presentations-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_presentations_r.py` and `backends/gap_presentations_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presentations_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presentations-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presentations-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 278: T20277
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 1.5h
- [ ] T20277 id = "T20277"
    order = 277
    prerequisites = ["T20275", "dzackgarza/cas-dsl#30:T20443"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Commutative rings (022-commutative-rings). Role: leaf. Items: `022.prime-element` (Sage: is_irreducible), `022.frobenius` (Sage: frobenius_endomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.99: Linear maps as objects (2 of 3); Modules over varying rings (1 of 2); Modules over varying rings (2 of 3); and 2 more categories
Deliverable: programs with claims for 2 obligations of `071-modules-over-rings-ext` and `026-modules-total`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/071.morphism`; it asks the program for the example ((Z->Z/3, Z/3 tensor Z/6=Z/3->Z/3)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 279: T20278
Paths: contract.pin
Budget: 0.25h
- [ ] T20278 id = "T20278"
    order = 278
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20229"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.99. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.99. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 280: T20279
Paths: backends/*_modules_over_rings_ext.py, leaves.json, audits/071-modules-over-rings-ext.txt, tests/**
Budget: 0.75h
- [ ] T20279 id = "T20279"
    order = 279
    prerequisites = ["T20278", "dzackgarza/cas-dsl#30:T20449"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules over varying rings (071-modules-over-rings-ext). Role: leaf. Items: `071.morphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [071-modules-over-rings-ext](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/071-modules-over-rings-ext.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_over_rings_ext.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_over_rings_ext.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/071-modules-over-rings-ext.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/071-modules-over-rings-ext.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 281: T20280
Paths: backends/*_modules_total.py, leaves.json, audits/026-modules-total.txt, tests/**
Budget: 0.75h
- [ ] T20280 id = "T20280"
    order = 280
    prerequisites = ["T20278", "dzackgarza/cas-dsl#30:T20450"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules over varying rings (026-modules-total). Role: leaf. Items: `026.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [026-modules-total](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/026-modules-total.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_total.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_total.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/026-modules-total.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/026-modules-total.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.100: Modules with an endomorphism (1 of 2)
Deliverable: programs with claims for 2 obligations of `endomorphism-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/endomorphism-modules.from-endomorphism`; it asks the program for the example ((ℤ², (x,y) ↦ (y,x))) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 282: T20281
Paths: contract.pin
Budget: 0.25h
- [ ] T20281 id = "T20281"
    order = 281
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20231"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.100. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.100. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 283: T20282
Paths: backends/*_endomorphism_modules.py, leaves.json, audits/endomorphism-modules.txt, tests/**
Budget: 1.5h
- [ ] T20282 id = "T20282"
    order = 282
    prerequisites = ["T20281", "dzackgarza/cas-dsl#30:T20454", "dzackgarza/cas-dsl#30:T20455"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with an endomorphism (endomorphism-modules). Role: leaf. Items: `endomorphism-modules.from-endomorphism` (Oscar: hom), `endomorphism-modules.characteristic-presentation` (CAP: AsLeftPresentation). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [endomorphism-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/endomorphism-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_endomorphism_modules.py` and `backends/gap_endomorphism_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endomorphism_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/endomorphism-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/endomorphism-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.101: Ideals with a chosen generating family (2 of 3)
Deliverable: programs with claims for 4 obligations of `generated-ideals`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/generated-ideals.free-cover-map`; it asks the program for the example (For (2,3) over ℤ, q(x,y)=2x+3y and q(−1,1)=1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 284: T20283
Paths: contract.pin
Budget: 0.25h
- [ ] T20283 id = "T20283"
    order = 283
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20233"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.101. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.101. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 285: T20284
Paths: backends/*_generated_ideals.py, leaves.json, audits/generated-ideals.txt, tests/**
Budget: 3h
- [ ] T20284 id = "T20284"
    order = 284
    prerequisites = ["T20283", "dzackgarza/cas-dsl#30:T20461"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals with a chosen generating family (generated-ideals). Role: leaf. Items: `generated-ideals.free-cover-map` (Singular: ideal), `generated-ideals.syzygies` (Sage: syzygy_module), `generated-ideals.cover-ideal-comparison` (Macaulay2: image), `generated-ideals.sum-product-generators` (Singular: mult). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [generated-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/generated-ideals.md) names the domain and the method. Answer the requests of each item in `backends/singular_generated_ideals.py`, `backends/sage_generated_ideals.py` and `backends/macaulay2_generated_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_generated_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/generated-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/generated-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.102: Integral domains (1 of 2); GCD domains (1 of 2); Matrices over a ring R (4 of 6); and 5 more categories
Deliverable: programs with claims for 12 obligations of `groebner-ideals`, `integral-domains`, `gcd-domains`, `bezout-domains`, `normalized-gcd-domains`, `principal-ideal-domains` and 1 more, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/groebner-ideals.buchberger-criterion`; it asks the program for the example (S(x²−y,xy−1)=x−y² for {x²−y,xy−1}, which is nonzero, so this is not a basis) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 286: T20285
Paths: contract.pin
Budget: 0.25h
- [ ] T20285 id = "T20285"
    order = 285
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20241"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.102. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.102. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 287: T20286
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 0.75h
- [ ] T20286 id = "T20286"
    order = 286
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20465"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Ideals of polynomial rings with a chosen monomial order and Gröbner basis (groebner-ideals). Role: leaf. Items: `groebner-ideals.buchberger-criterion` (Sage: basis_is_groebner). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 288: T20287
Paths: backends/*_integral_domains.py, leaves.json, audits/integral-domains.txt, tests/**
Budget: 2.25h
- [ ] T20287 id = "T20287"
    order = 287
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20466"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral domains (integral-domains). Role: leaf. Items: `integral-domains.is-integral-domain` (Sage: is_integral_domain), `integral-domains.associates-and-divisibility-order` (GAP: IsAssociated, StandardAssociate), `integral-domains.irreducible-element` (Sage: is_irreducible, irreducible_element). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integral-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integral-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_domains.py` and `backends/gap_integral_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integral-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integral-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 289: T20288
Paths: backends/*_gcd_domains.py, leaves.json, audits/gcd-domains.txt, tests/**
Budget: 2.25h
- [ ] T20288 id = "T20288"
    order = 288
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20467"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement GCD domains (gcd-domains). Role: leaf. Items: `gcd-domains.gcd` (Sage: gcd), `gcd-domains.content` (Sage: content, is_primitive), `gcd-domains.gcd-of-polynomials` (Sage: gcd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [gcd-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/gcd-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_gcd_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_gcd_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/gcd-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/gcd-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 290: T20289
Paths: backends/*_bezout_domains.py, leaves.json, audits/bezout-domains.txt, tests/**
Budget: 1.5h
- [ ] T20289 id = "T20289"
    order = 289
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20468"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bézout domains (bezout-domains). Role: leaf. Items: `bezout-domains.is-bezout` (own algorithm), `bezout-domains.bezout-identity` (Sage: xgcd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bezout-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bezout-domains.md) names the domain and the method. Answer the requests of each item in `backends/python_bezout_domains.py` and `backends/sage_bezout_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bezout_domains.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bezout-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bezout-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 291: T20290
Paths: backends/*_normalized_gcd_domains.py, leaves.json, audits/normalized-gcd-domains.txt, tests/**
Budget: 0.75h
- [ ] T20290 id = "T20290"
    order = 290
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20470"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement GCD domains with a chosen unit-normal form (normalized-gcd-domains). Role: leaf. Items: `normalized-gcd-domains.normal-form` (Sage: canonical_associate, monic). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [normalized-gcd-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/normalized-gcd-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_normalized_gcd_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_normalized_gcd_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/normalized-gcd-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/normalized-gcd-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 292: T20291
Paths: backends/*_principal_ideal_domains.py, leaves.json, audits/principal-ideal-domains.txt, tests/**
Budget: 0.75h
- [ ] T20291 id = "T20291"
    order = 291
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20471"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Principal ideal domains (principal-ideal-domains). Role: leaf. Items: `principal-ideal-domains.is-pid` (PARI: bnfinit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [principal-ideal-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/principal-ideal-domains.md) names the domain and the method. Answer the requests of each item in `backends/pari_principal_ideal_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_principal_ideal_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/principal-ideal-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/principal-ideal-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 293: T20292
Paths: backends/*_euclidean_domains.py, leaves.json, audits/euclidean-domains.txt, tests/**
Budget: 0.75h
- [ ] T20292 id = "T20292"
    order = 292
    prerequisites = ["T20285", "dzackgarza/cas-dsl#30:T20472"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Euclidean domains (euclidean-domains). Role: leaf. Items: `euclidean-domains.is-euclidean` (Sage: is_euclidean_domain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [euclidean-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/euclidean-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_euclidean_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_euclidean_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/euclidean-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/euclidean-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.103: Euclidean domains with chosen function and division (1 of 2); Unique factorisation domains (1 of 2); Fields (4 of 6)
Deliverable: programs with claims for 10 obligations of `euclidean-domains-with-function`, `unique-factorization-domains` and `023-fields`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/euclidean-domains-with-function.division`; it asks the program for the example (x³ by x²+1: q=x, r=−x; −7 by 2: floor (−4,1), truncated (−3,−1)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 294: T20293
Paths: contract.pin
Budget: 0.25h
- [ ] T20293 id = "T20293"
    order = 293
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20245"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.103. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.103. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 295: T20294
Paths: backends/*_euclidean_domains_with_function.py, leaves.json, audits/euclidean-domains-with-function.txt, tests/**
Budget: 1.5h
- [ ] T20294 id = "T20294"
    order = 294
    prerequisites = ["T20293", "dzackgarza/cas-dsl#30:T20475"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Euclidean domains with chosen function and division (euclidean-domains-with-function). Role: leaf. Items: `euclidean-domains-with-function.function` (Sage: euclidean_degree), `euclidean-domains-with-function.division` (Sage: quo_rem, mod). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [euclidean-domains-with-function](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/euclidean-domains-with-function.md) names the domain and the method. Answer the requests of each item in `backends/sage_euclidean_domains_with_function.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_euclidean_domains_with_function.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/euclidean-domains-with-function.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/euclidean-domains-with-function.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 296: T20295
Paths: backends/*_unique_factorization_domains.py, leaves.json, audits/unique-factorization-domains.txt, tests/**
Budget: 2.25h
- [ ] T20295 id = "T20295"
    order = 295
    prerequisites = ["T20293", "dzackgarza/cas-dsl#30:T20476"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Unique factorisation domains (unique-factorization-domains). Role: leaf. Items: `unique-factorization-domains.is-ufd` (Sage: is_unique_factorization_domain), `unique-factorization-domains.factorisation` (Sage: factor, factor), `unique-factorization-domains.polynomial-factorisation` (Sage: factor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unique-factorization-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unique-factorization-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_unique_factorization_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unique_factorization_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unique-factorization-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unique-factorization-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 297: T20296
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
- [ ] T20296 id = "T20296"
    order = 296
    prerequisites = ["T20293", "dzackgarza/cas-dsl#30:T20477"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields), part 1 of 2. Role: leaf. Items: `023.splitting-field` (Sage: splitting_field), `023.algebraic-closure` (Sage: algebraic_closure), `023.separable-and-perfect` (Sage: is_perfect), `023.normal-and-galois` (PARI: galoisinit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/pari_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 298: T20297
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 0.75h
- [ ] T20297 id = "T20297"
    order = 297
    prerequisites = ["T20293", "dzackgarza/cas-dsl#30:T20477"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Fields (023-fields), part 2 of 2. Role: leaf. Items: `023.inclusion-factor-field` (Sage: gcd, lcm, xgcd, quo_rem, factor, euclidean_degree). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.104: The integers and their residue rings (2 of 4); Finite fields (1 of 2)
Deliverable: programs with claims for 19 obligations of `integer-ring` and `finite-fields`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/integer-ring.to-euclidean`; it asks the program for the example (gcd(−4,6)=2, −7=4·(−2)+1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 299: T20298
Paths: contract.pin
Budget: 0.25h
- [ ] T20298 id = "T20298"
    order = 298
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20249"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.104. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.104. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 300: T20299
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 3h
- [ ] T20299 id = "T20299"
    order = 299
    prerequisites = ["T20298", "dzackgarza/cas-dsl#30:T20480"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement The integers and their residue rings (integer-ring), part 1 of 3. Role: leaf. Items: `integer-ring.to-euclidean` (Sage: gcd), `integer-ring.is-prime` (Sage: is_prime, is_irreducible), `integer-ring.primes` (Sage: prime_range, primes_first_n, nth_prime, primes, prime_powers, prime_powers), `integer-ring.prime-search` (Sage: next_prime, previous_prime, next_prime_power, random_prime). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 301: T20300
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 3h
- [ ] T20300 id = "T20300"
    order = 300
    prerequisites = ["T20298", "dzackgarza/cas-dsl#30:T20480", "dzackgarza/cas-dsl#30:T20481"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement The integers and their residue rings (integer-ring), part 2 of 3. Role: leaf. Items: `integer-ring.integer-roots` (Sage: isqrt, is_perfect_power, perfect_power, is_power_of, nth_root, is_square), `integer-ring.prime-power-test` (Sage: is_prime_power), `integer-ring.integer-logarithm` (Sage: exact_log), `integer-ring.digits` (Sage: digits, balanced_digits, ndigits, trailing_zero_bits, popcount, nbits …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 302: T20301
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 2.25h
- [ ] T20301 id = "T20301"
    order = 301
    prerequisites = ["T20298", "dzackgarza/cas-dsl#30:T20481"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement The integers and their residue rings (integer-ring), part 3 of 3. Role: leaf. Items: `integer-ring.factorisation-methods` (Sage: factor, trial_division, smooth_part, factor_trial_division), `integer-ring.residue-sets` (Sage: quadratic_residues, coprime_integers), `integer-ring.square-guards` (Sage: isqrt, is_square). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 303: T20302
Paths: backends/*_finite_fields.py, leaves.json, audits/finite-fields.txt, tests/**
Budget: 3h
- [ ] T20302 id = "T20302"
    order = 302
    prerequisites = ["T20298", "dzackgarza/cas-dsl#30:T20482"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finite fields (finite-fields), part 1 of 2. Role: leaf. Items: `finite-fields.existence-and-uniqueness` (Sage: FiniteFieldFactory), `finite-fields.presentation` (Sage: irreducible_element, modulus), `finite-fields.to-finite-sets` (Sage: FiniteFieldFactory, cardinality), `finite-fields.embeddings-and-lattice` (Sage: algebraic_closure, embeddings, an_embedding). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 304: T20303
Paths: backends/*_finite_fields.py, leaves.json, audits/finite-fields.txt, tests/**
Budget: 3h
- [ ] T20303 id = "T20303"
    order = 303
    prerequisites = ["T20298", "dzackgarza/cas-dsl#30:T20482", "dzackgarza/cas-dsl#30:T20483"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Finite fields (finite-fields), part 2 of 2. Role: leaf. Items: `finite-fields.multiplicative-generator` (Sage: multiplicative_generator, multiplicative_order), `finite-fields.conway-polynomials` (Sage: conway_polynomial, exists_conway_polynomial), `finite-fields.discrete-logarithm` (Sage: discrete_log), `finite-fields.squares-and-powers` (Sage: quadratic_nonresidue, is_square, nth_root). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.105: The integers and their residue rings (3 of 4); Polynomial rings with chosen variables (3 of 5)
Deliverable: programs with claims for 3 obligations of `integer-ring` and `polynomial-rings`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/integer-ring.legendre-symbol`; it asks the program for the example ((2/7)=1 (3²=2), (3/7)=−1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 305: T20304
Paths: contract.pin
Budget: 0.25h
- [ ] T20304 id = "T20304"
    order = 304
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20252"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.105. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.105. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 306: T20305
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 1.5h
- [ ] T20305 id = "T20305"
    order = 305
    prerequisites = ["T20304", "dzackgarza/cas-dsl#30:T20486"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement The integers and their residue rings (integer-ring). Role: leaf. Items: `integer-ring.legendre-symbol` (Sage: legendre_symbol), `integer-ring.kronecker-symbol` (Sage: kronecker_symbol, kronecker). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 307: T20306
Paths: backends/*_polynomial_rings.py, leaves.json, audits/polynomial-rings.txt, tests/**
Budget: 0.75h
- [ ] T20306 id = "T20306"
    order = 306
    prerequisites = ["T20304", "dzackgarza/cas-dsl#30:T20487"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Polynomial rings with chosen variables (polynomial-rings). Role: leaf. Items: `polynomial-rings.roots-with-multiplicity` (Sage: roots, any_root, complex_roots). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [polynomial-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/polynomial-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_polynomial_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_polynomial_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/polynomial-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/polynomial-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

<!-- itree-task-document:v1:end -->
