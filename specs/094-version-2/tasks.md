# Tasks for Version 2: native implementations of the ordinary categories: sets, orders, groups, rings, modules [dzackgarza/lean-cas-dsl-leaves#18](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/18)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `094-version-2`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v2.30: Iterate an endomorphism from a specified value in a number set
Deliverable: A caller can run `001.naturals` (with X=ℕ, x=1, g(k)=2k, u(10)=1024) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Iterate an endomorphism from a specified value in a number set”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.naturals`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U02: T20001
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20001 id = "T20001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20002", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.30. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.30. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20002 uses T20002."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20001 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U03: T20002
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20002 id = "T20002"
    order = 1
    prerequisites = ["T20001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to iterate an endomorphism from a specified value in a number set. Role: leaf. Items: `001.naturals` (Sage: NonNegativeIntegers), `001.number-sets` (SymPy: Integers Rationals Reals Complexes). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/sympy_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.400: Compute the limit of a diagram of sets from equalizers and pullbacks
Deliverable: A caller can run `001.limit` (the limit of …→ℤ/8→ℤ/4→ℤ/2 (reductions) is infinite and maps onto each ℤ/2^k) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the limit of a diagram of sets from equalizers and pullbacks”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.limit`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `001.pullback` (the pullback of mod 2:[4]→[2] and id is [4] with p=id). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U372: T29032
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29032 id = "T29032"
    order = 2
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29001", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20003", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.400. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.400. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29001 uses T29001; T20003 uses T20003; T20004 uses T20004."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29032 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U341: T29001
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29001 id = "T29001"
    order = 3
    prerequisites = ["T29032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the limit of a diagram of sets from equalizers and pullbacks (`001.equal-elements`). Role: leaf. Items: `001.equal-elements` (CAP: IsEqualForElementsOfFinSets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/sympy_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U04: T20003
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20003 id = "T20003"
    order = 4
    prerequisites = ["T29032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the limit of a diagram of sets from equalizers and pullbacks (`001.pullback`). Role: leaf. Items: `001.initial` (CAP: InitialObject UniversalMorphismFromInitialObject), `001.equalizer` (CAP: Equalizer EmbeddingOfEqualizer UniversalMorphismIntoEqualizer), `001.pullback` (CAP: DirectProduct Equalizer (composed)). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U05: T20004
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20004 id = "T20004"
    order = 5
    prerequisites = ["T29032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the limit of a diagram of sets from equalizers and pullbacks (`001.limit`). Role: leaf. Items: `001.limit` (CAP: Limit ProjectionInFactorOfLimit UniversalMorphismIntoLimit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.401: Determine whether a map has an inverse or only a section
Deliverable: A caller can run `001.inverse` (the inverse of n↦n+1 on ℤ sends 0 to −1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine whether a map has an inverse or only a section”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.inverse`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `001.section` (q:ℤ→ℤ/2 has exactly the sections choosing one even and one odd integer). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U373: T29033
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29033 id = "T29033"
    order = 6
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29002", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T29003", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.401. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.401. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29002 uses T29002; T29003 uses T29003; T29004 uses T29003, T29004."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29033 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U342: T29002
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29002 id = "T29002"
    order = 7
    prerequisites = ["T29033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine whether a map has an inverse or only a section (`001.is-surjective`). Role: leaf. Items: `001.is-surjective` (Sage: is_surjective). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/sympy_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U343: T29003
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29003 id = "T29003"
    order = 8
    prerequisites = ["T29033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine whether a map has an inverse or only a section (`001.is-injective`). Role: leaf. Items: `001.is-injective` (Sage: is_injective). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U344: T29004
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29004 id = "T29004"
    order = 9
    prerequisites = ["T29033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine whether a map has an inverse or only a section (`001.inverse`). Role: leaf. Items: `001.inverse` (GAP: InverseGeneralMapping RestrictedInverseGeneralMapping), `001.section` (Sage: section). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.402: Evaluate a family of maps on tuples and compare the curried function
Deliverable: A caller can run `001.evaluate-at-points` (the point 5:1→ℤ composed with n↦n+1 is the point 6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate a family of maps on tuples and compare the curried function”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.evaluate-at-points`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U374: T29034
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29034 id = "T29034"
    order = 10
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29004", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20006", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.402. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.402. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29005 uses T29005; T20009 uses T20010."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29034 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U345: T29005
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29005 id = "T29005"
    order = 11
    prerequisites = ["T29034"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate a family of maps on tuples and compare the curried function (`001.hom-set`). Role: leaf. Items: `001.hom-set` (Sage: FiniteSetMaps cardinality). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py` and `backends/sage_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U10: T20009
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20009 id = "T20009"
    order = 12
    prerequisites = ["T29034"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate a family of maps on tuples and compare the curried function (`001.evaluate-at-points`). Role: leaf. Items: `001.evaluate-at-points` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.403: Factor a function through its image and compare all mono factorizations
Deliverable: A caller can run `001.factor-through-mono` (n↦4n:ℤ→ℤ factors through n↦2n by n↦2n) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Factor a function through its image and compare all mono factorizations”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.factor-through-mono`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `001.mono-epi-factorisation` (in the square with e:[2]→1, m=id_1 the diagonal is id_1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U375: T29035
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29035 id = "T29035"
    order = 13
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29005", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T29007", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.403. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.403. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20005 uses T29006, T20005; T20010 uses T20011."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29035 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U06: T20005
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20005 id = "T20005"
    order = 14
    prerequisites = ["T29035"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a function through its image and compare all mono factorizations (`001.factor-through-mono`). Role: leaf. Items: `001.image` (Sage: image_set), `001.factor-through-mono` (CAP: Lift IsLiftable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U11: T20010
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20010 id = "T20010"
    order = 15
    prerequisites = ["T29035"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a function through its image and compare all mono factorizations (`001.mono-epi-factorisation`). Role: leaf. Items: `001.mono-epi-factorisation` (CAP: Lift). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.31: Classify subsets by predicates and compute the image adjunction
Deliverable: A caller can run `001.image-preimage-adjunction` (for f=n↦n² on ℤ, f_*({1}) is the set of non-squares; it does not contain 1, since −1∉{1}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify subsets by predicates and compute the image adjunction”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.image-preimage-adjunction`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U07: T20006
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20006 id = "T20006"
    order = 16
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20005", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T29008", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.31. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.31. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20007 uses T20008; T20008 uses T20009; T29008 uses T29010."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20006 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U08: T20007
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20007 id = "T20007"
    order = 17
    prerequisites = ["T20006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify subsets by predicates and compute the image adjunction (`001.image-preimage-adjunction`). Role: leaf. Items: `001.subobject-classifier` (CAP: SubobjectClassifier ClassifyingMorphismOfSubobject), `001.powerset` (Sage: Subsets), `001.powerset-preimage` (CAP: Preimage), `001.image-preimage-adjunction` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py`, `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U09: T20008
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20008 id = "T20008"
    order = 18
    prerequisites = ["T20006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify subsets by predicates and compute the image adjunction (`001.singleton`). Role: leaf. Items: `001.singleton` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/gap_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U348: T29008
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29008 id = "T29008"
    order = 19
    prerequisites = ["T20006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify subsets by predicates and compute the image adjunction (`001.generated-subset`). Role: leaf. Items: `001.generated-subset` (Sage: RecursivelyEnumeratedSet graded_component breadth_first_search_iterator). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.404: Compute the quotient by a generated equivalence and compare it with the image
Deliverable: A caller can run `073.generated-equivalence` (R={(0,1),(2,1)} on [4]: classes {0,1,2},{3}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the quotient by a generated equivalence and compare it with the image”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/073.generated-equivalence`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `001.quotient` (ℤ/(a~b iff 3|a−b) has 3 elements). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U376: T29036
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29036 id = "T29036"
    order = 20
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29006", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20007", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.404. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.404. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29006 uses T29007, T29008; T20011 uses T20012."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29036 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U346: T29006
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29006 id = "T29006"
    order = 21
    prerequisites = ["T29036"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the quotient by a generated equivalence and compare it with the image (`001.quotient`). Role: leaf. Items: `001.quotient` (Sage: DisjointSet), `001.quotient-map` (CAP: UniversalMorphismFromCoequalizer (does not check it)). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/gap_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U12: T20011
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20011 id = "T20011"
    order = 22
    prerequisites = ["T29036"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the quotient by a generated equivalence and compare it with the image (`073.generated-equivalence`). Role: leaf. Items: `073.generated-equivalence` (Sage: union). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.406: Produce and check a rational approximation in the required error fibre
Deliverable: A caller can run `001.approximate-real` ((7/5, 1/50) lies in A_{√2, 1/10}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Produce and check a rational approximation in the required error fibre”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.approximate-real`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U377: T29037
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29037 id = "T29037"
    order = 23
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29009", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.406. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.406. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29010 uses T29013."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29037 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U350: T29010
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29010 id = "T29010"
    order = 24
    prerequisites = ["T29037"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to produce and check a rational approximation in the required error fibre. Role: leaf. Items: `001.approximate-real` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_sets.py` and `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.32: Form colimits of sets by gluing along a common domain
Deliverable: A caller can run `001.colimit` (the colimit of the constant diagram 1 on a discrete category with 3 objects has 3 elements) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Form colimits of sets by gluing along a common domain”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.colimit`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U13: T20012
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20012 id = "T20012"
    order = 25
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20009", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.32. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.32. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20013 uses T20015."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20012 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U14: T20013
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20013 id = "T20013"
    order = 26
    prerequisites = ["T20012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to form colimits of sets by gluing along a common domain. Role: leaf. Items: `001.coequalizer` (CAP: Coequalizer ProjectionOntoCoequalizer UniversalMorphismFromCoequalizer), `001.colimit` (CAP: Colimit InjectionOfCofactorOfColimit UniversalMorphismFromColimit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.200: Send a commuting square of functions to the induced map of images
Deliverable: A caller can run `041.arrow-map` (at id_X the component is id_X) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Send a commuting square of functions to the induced map of images”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/041.arrow-map`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `categories.category` (the category with objects 0,1 and one non-identity morphism 0→1 has 3 morphisms). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U308: T28001
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28001 id = "T28001"
    order = 27
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20010", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20011", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.200. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.200. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20014 uses T20016, T20017; T20015 uses T20018."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28001 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U15: T20014
Paths: backends/*_arrows_sets.py, leaves.json, audits/041-arrows-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20014 id = "T20014"
    order = 28
    prerequisites = ["T28001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to send a commuting square of functions to the induced map of images (`041.arrow-map`). Role: leaf. Items: `041.arrow` (CAP: MapOfFinSets), `041.square` (Catlab: as spans), `041.arrow-map` (own algorithm), `041.element-family` (Sage: Family FiniteFamily LazyFamily TrivialFamily). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [041-arrows-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/041-arrows-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_arrows_sets.py`, `backends/catlab_arrows_sets.py`, `backends/python_arrows_sets.py` and `backends/sage_arrows_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/041-arrows-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/041-arrows-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U16: T20015
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20015 id = "T20015"
    order = 29
    prerequisites = ["T28001"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to send a commuting square of functions to the induced map of images (`categories.category`). Role: leaf. Items: `categories.category` (CAP: CreateCapCategory CapCategory), `categories.functor` (Sage: Functor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/gap_categories.py` and `backends/sage_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.34: Compare powers of cardinals and locate them in the aleph and beth sequences
Deliverable: A caller can run `003.beth` (|ℝ×ℝ|=ℶ_1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare powers of cardinals and locate them in the aleph and beth sequences”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/003.beth`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `003.aleph` (ℵ_1≤2^ℵ₀). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U17: T20016
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20016 id = "T20016"
    order = 30
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20013", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.34. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.34. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20017 uses T20021; T20018 uses T20021, T20022."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20016 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U18: T20017
Paths: backends/*_cardinals.py, leaves.json, audits/003-cardinals.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20017 id = "T20017"
    order = 31
    prerequisites = ["T20016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare powers of cardinals and locate them in the aleph and beth sequences (`003.cardinal`). Role: leaf. Items: `003.cardinal` (own algorithm), `003.sum` (own algorithm), `003.product` (Sage: cardinality), `003.power` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [003-cardinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/003-cardinals.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinals.py` and `backends/sage_cardinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/003-cardinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/003-cardinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U19: T20018
Paths: backends/*_cardinals.py, leaves.json, audits/003-cardinals.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20018 id = "T20018"
    order = 32
    prerequisites = ["T20016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare powers of cardinals and locate them in the aleph and beth sequences (`003.beth`). Role: leaf. Items: `003.to-natural` (own algorithm), `003.beth` (own algorithm), `003.equality` (own algorithm), `003.aleph` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [003-cardinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/003-cardinals.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/003-cardinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/003-cardinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.201: Transport two-element subsets through bijections and count the possible transports
Deliverable: A caller can run `002.iso-set` (|Iso([3],[3])|=6, Iso([2],[3])=∅) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Transport two-element subsets through bijections and count the possible transports”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/002.iso-set`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U309: T28002
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28002 id = "T28002"
    order = 33
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20014", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.201. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.201. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20019 uses T20023."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28002 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U20: T20019
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20019 id = "T20019"
    order = 34
    prerequisites = ["T28002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport two-element subsets through bijections and count the possible transports. Role: leaf. Items: `002.iso` (Sage: FiniteSetMap_MN), `002.compose` (GAP: CompositionMapping InverseGeneralMapping), `002.iso-set` (Sage: FiniteSetMaps all maps, bijections by filter). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py` and `backends/gap_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.405: Compare finite words with the multisets and subsets of their letters
Deliverable: A caller can run `001.multisets` (for {2,2,3}, count of 2 is 2, support {2,3}, size 3; under n↦n mod 1 it maps to {0,0,0}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare finite words with the multisets and subsets of their letters”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/001.multisets`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U378: T29038
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29038 id = "T29038"
    order = 35
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29010", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.405. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.405. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29007 uses T29009; T29009 uses T29009, T29012."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29038 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U347: T29007
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29007 id = "T29007"
    order = 36
    prerequisites = ["T29038"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare finite words with the multisets and subsets of their letters (`001.finite-subsets`). Role: leaf. Items: `001.finite-subsets` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py`, `backends/gap_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U349: T29009
Paths: backends/*_sets.py, leaves.json, audits/001-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29009 id = "T29009"
    order = 37
    prerequisites = ["T29038"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare finite words with the multisets and subsets of their letters (`001.multisets`). Role: leaf. Items: `001.multisets` (Sage: OrderedMultisetPartitionsIntoSets (related)), `001.lists` (Sage: FiniteWords). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [001-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/001-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_sets.py` and `backends/python_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/001-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/001-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.35: Count a finite set by the fibres of a map and check the pigeonhole bound
Deliverable: A caller can run `005.from-enumerated` (((a,b),2) and ((b,a),2) both map to {a,b}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Count a finite set by the fibres of a map and check the pigeonhole bound”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/005.from-enumerated`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U21: T20020
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20020 id = "T20020"
    order = 38
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20016", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.35. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.35. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20021 uses T20027, T20028."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20020 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U22: T20021
Paths: backends/*_finite_sets.py, leaves.json, audits/005-finite-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20021 id = "T20021"
    order = 39
    prerequisites = ["T20020"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to count a finite set by the fibres of a map and check the pigeonhole bound. Role: leaf. Items: `005.from-enumerated` (own algorithm), `005.finite-limits` (CAP: DirectProduct Equalizer), `005.finite-colimits` (CAP: Coproduct Coequalizer), `005.function-sets` (Sage: FiniteSetMaps). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [005-finite-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/005-finite-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_sets.py`, `backends/gap_finite_sets.py` and `backends/sage_finite_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/005-finite-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/005-finite-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.202: Distinguish preorders, partial orders and linear orders on the same set
Deliverable: A caller can run `preorders.preorder` (on ℤ, a ≤ b :⇔ |a| ≤ |b| is a preorder with −1 ≤ 1 ≤ −1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Distinguish preorders, partial orders and linear orders on the same set”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/preorders.preorder`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `008.poset` (divisibility on {1,2,3,6} is a poset), `009.linear-order` ({1,2,4} by divisibility). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U310: T28003
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28003 id = "T28003"
    order = 40
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20017", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20018", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20029", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.202. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.202. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20022 uses T20030; T20023 uses T20031; T20036 uses T20050."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28003 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U23: T20022
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20022 id = "T20022"
    order = 41
    prerequisites = ["T28003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish preorders, partial orders and linear orders on the same set (`preorders.preorder`). Role: leaf. Items: `preorders.preorder` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U24: T20023
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20023 id = "T20023"
    order = 42
    prerequisites = ["T28003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish preorders, partial orders and linear orders on the same set (`008.poset`). Role: leaf. Items: `008.poset` (Sage: Poset with an element list and a comparison function). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U37: T20036
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20036 id = "T20036"
    order = 43
    prerequisites = ["T28003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to distinguish preorders, partial orders and linear orders on the same set (`009.linear-order`). Role: leaf. Items: `009.linear-order` (Sage: FinitePoset.is_chain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.36: Recognize when two injections represent the same subset
Deliverable: A caller can run `006.equal-subobjects` ({n : 6 divides n}=2ℤ∩3ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recognize when two injections represent the same subset”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/006.equal-subobjects`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `006.inclusion-to-arrows` (the reflection of [2]→[2] constant 0 is {0}⊂[2]). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U25: T20024
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20024 id = "T20024"
    order = 44
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20020", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20021", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.36. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.36. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20025 uses T20034; T20026 uses T20034, T20035; T20027 uses T20035, T20036."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20024 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U26: T20025
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20025 id = "T20025"
    order = 45
    prerequisites = ["T20024"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize when two injections represent the same subset (`006.from-mono`). Role: leaf. Items: `006.from-mono` (Sage: ImageSubobject), `006.morphism` (CAP: LiftAlongMonomorphism), `006.domain` (Sage: lift), `006.inclusion-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py`, `backends/gap_subobjects_sets.py` and `backends/python_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U27: T20026
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20026 id = "T20026"
    order = 46
    prerequisites = ["T20024"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize when two injections represent the same subset (`006.inclusion-to-arrows`). Role: leaf. Items: `006.inclusion-to-arrows` (own algorithm), `006.empty` (own algorithm), `006.from-predicate` (Sage: ConditionSet), `006.mono-over` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_sets.py` and `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U28: T20027
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20027 id = "T20027"
    order = 47
    prerequisites = ["T20024"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize when two injections represent the same subset (`006.equal-subobjects`). Role: leaf. Items: `006.contains` (Sage: __contains__), `006.equal-subobjects` (GAP: IsEqualSet), `006.inclusion` (Sage: issubset issuperset), `006.selected-inclusions` (Sage: has_coerce_map_from). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py` and `backends/gap_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.407: Compute Boolean operations and the two adjoints of inverse image
Deliverable: A caller can run `006.meet` (4ℤ∩6ℤ=12ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute Boolean operations and the two adjoints of inverse image”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/006.meet`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U379: T29039
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29039 id = "T29039"
    order = 48
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29011", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20023", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.407. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.407. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20028 uses T29015; T20030 uses T20039."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29039 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U29: T20028
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20028 id = "T20028"
    order = 49
    prerequisites = ["T29039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute Boolean operations and the two adjoints of inverse image (`006.meet`). Role: leaf. Items: `006.meet` (Sage: intersection), `006.join` (Sage: union Set_object_union), `006.complement` (Sage: complement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U31: T20030
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20030 id = "T20030"
    order = 50
    prerequisites = ["T29039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute Boolean operations and the two adjoints of inverse image (`006.preimage`). Role: leaf. Items: `006.preimage` (GAP: PreImagesSet), `006.direct-image` (Sage: ImageSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_subobjects_sets.py` and `backends/sage_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.37: Transport a point predicate along a bijection and recover its extent
Deliverable: A caller can run `043.transport` (b(n)=n+1 sends "n even" to "n odd") in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Transport a point predicate along a bijection and recover its extent”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/043.transport`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `042.iso` (x↦−x is an isomorphism (ℕ⊂ℤ)≅(−ℕ⊂ℤ)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U30: T20029
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20029 id = "T20029"
    order = 51
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20024", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20025", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.37. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.37. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20031 uses T20041; T20032 uses T20043, T20044."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20029 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U32: T20031
Paths: backends/*_core_subobjects_sets.py, leaves.json, audits/042-core-subobjects-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20031 id = "T20031"
    order = 52
    prerequisites = ["T20029"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport a point predicate along a bijection and recover its extent (`042.iso`). Role: leaf. Items: `042.iso` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [042-core-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/042-core-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/042-core-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/042-core-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U33: T20032
Paths: backends/*_subsets_point_predicates.py, leaves.json, audits/043-subsets-point-predicates.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20032 id = "T20032"
    order = 53
    prerequisites = ["T20029"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport a point predicate along a bijection and recover its extent (`043.transport`). Role: leaf. Items: `043.object` (own algorithm), `043.transport` (own algorithm), `043.boolean-operations` (SymPy: And Or Not), `043.point-lift` (CAP: LiftAlongMonomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [043-subsets-point-predicates](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/043-subsets-point-predicates.md) names the domain and the method. Answer the requests of each item in `backends/python_subsets_point_predicates.py`, `backends/sympy_subsets_point_predicates.py` and `backends/gap_subsets_point_predicates.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subsets_point_predicates.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/043-subsets-point-predicates.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/043-subsets-point-predicates.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.38: Decide equality and containment by quantifying over subsets
Deliverable: A caller can run `044.object` ((∅⊂[2], |A|=1) has Φ true at 2 subsets) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Decide equality and containment by quantifying over subsets”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/044.object`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `042.contains` (contains(2ℤ⊂ℤ) evaluated at 4 is true). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U34: T20033
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20033 id = "T20033"
    order = 54
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20027", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20028", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.38. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.38. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20034 uses T20047, T20048; T20035 uses T20049."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20033 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U35: T20034
Paths: backends/*_subsets_subset_predicates.py, leaves.json, audits/044-subsets-subset-predicates.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20034 id = "T20034"
    order = 55
    prerequisites = ["T20033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to decide equality and containment by quantifying over subsets (`044.object`). Role: leaf. Items: `044.object` (own algorithm), `044.transport` (own algorithm), `044.boolean-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [044-subsets-subset-predicates](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/044-subsets-subset-predicates.md) names the domain and the method. Answer the requests of each item in `backends/python_subsets_subset_predicates.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subsets_subset_predicates.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/044-subsets-subset-predicates.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/044-subsets-subset-predicates.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U36: T20035
Paths: backends/*_core_subobjects_sets.py, leaves.json, audits/042-core-subobjects-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20035 id = "T20035"
    order = 56
    prerequisites = ["T20033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to decide equality and containment by quantifying over subsets (`042.contains`). Role: leaf. Items: `042.contains` (own algorithm), `042.set-eq` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [042-core-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/042-core-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/042-core-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/042-core-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.204: Compare maps of sets by transporting their graphs
Deliverable: A caller can run `041.isomorphism` (maps [3]→[2] with fibre sizes (2,1) and (1,2) are isomorphic) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare maps of sets by transporting their graphs”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/041.isomorphism`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U312: T28005
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28005 id = "T28005"
    order = 57
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20030", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.204. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.204. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20037 uses T20051."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28005 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U38: T20037
Paths: backends/*_arrows_sets.py, leaves.json, audits/041-arrows-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20037 id = "T20037"
    order = 58
    prerequisites = ["T28005"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare maps of sets by transporting their graphs. Role: leaf. Items: `041.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [041-arrows-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/041-arrows-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/041-arrows-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/041-arrows-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.39: Recover a family from its fibres and compute dependent products over its base
Deliverable: A caller can run `060.dependent-product` (h:[2]→[1]: (X_0,X_1)↦X_0×X_1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a family from its fibres and compute dependent products over its base”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/060.dependent-product`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U39: T20038
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20038 id = "T20038"
    order = 59
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20032", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.39. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.39. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20039 uses T20054; T20040 uses T20055."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20038 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U40: T20039
Paths: backends/*_slice_sets.py, leaves.json, audits/060-slice-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20039 id = "T20039"
    order = 60
    prerequisites = ["T20038"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a family from its fibres and compute dependent products over its base (`060.object`). Role: leaf. Items: `060.object` (Sage: SetsWithGrading), `060.morphism` (own algorithm), `060.base-change` (CAP: FiberProduct), `060.to-families` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [060-slice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/060-slice-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_slice_sets.py`, `backends/python_slice_sets.py` and `backends/gap_slice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_slice_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/060-slice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/060-slice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U41: T20040
Paths: backends/*_slice_sets.py, leaves.json, audits/060-slice-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20040 id = "T20040"
    order = 61
    prerequisites = ["T20038"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a family from its fibres and compute dependent products over its base (`060.dependent-product`). Role: leaf. Items: `060.dependent-product` (CAP: ExponentialOnObjects case A→1 constant family). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [060-slice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/060-slice-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_slice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_slice_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/060-slice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/060-slice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.205: Exhibit an adjunction by its natural bijections of hom-sets
Deliverable: A caller can run `categories.adjunction` (062.add-point ⊣ 062.forget) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Exhibit an adjunction by its natural bijections of hom-sets”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/categories.adjunction`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `categories.hom-functor` (Sets([2],[3]) has 9 elements). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U313: T28006
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28006 id = "T28006"
    order = 62
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20033", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.205. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.205. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20041 uses T20057; T20042 uses T20057, T20058."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28006 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U42: T20041
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20041 id = "T20041"
    order = 63
    prerequisites = ["T28006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to exhibit an adjunction by its natural bijections of hom-sets (`categories.hom-functor`). Role: leaf. Items: `categories.natural-transformation` (CAP: NaturalTransformation AddNaturalTransformationFunction …), `categories.opposite` (Sage: reversed), `categories.product` (CAP: IsCapProductCategory), `categories.hom-functor` (Sage: Homset Hom End domain codomain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/gap_categories.py` and `backends/sage_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U43: T20042
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20042 id = "T20042"
    order = 64
    prerequisites = ["T28006"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to exhibit an adjunction by its natural bijections of hom-sets (`categories.adjunction`). Role: leaf. Items: `categories.functor-category` (own algorithm), `categories.adjunction` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/python_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.40: Compare cobase change under a set with base change in the opposite category
Deliverable: A caller can run `061.cobase-change` (along A→1 with A≠∅ the image of A is collapsed to one point: X/i(A); for A=∅ a point is added) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare cobase change under a set with base change in the opposite category”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/061.cobase-change`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U44: T20043
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20043 id = "T20043"
    order = 65
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20035", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.40. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.40. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20044 uses T20061."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20043 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U45: T20044
Paths: backends/*_coslice_sets.py, leaves.json, audits/061-coslice-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20044 id = "T20044"
    order = 66
    prerequisites = ["T20043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare cobase change under a set with base change in the opposite category. Role: leaf. Items: `061.object` (own algorithm), `061.morphism` (own algorithm), `061.cobase-change` (CAP: Pushout). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [061-coslice-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/061-coslice-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_coslice_sets.py` and `backends/gap_coslice_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_coslice_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/061-coslice-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/061-coslice-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.206: Compute a smash product and a cokernel with the specified basepoints
Deliverable: A caller can run `062.pointed-set` (n↦2n is a map (ℤ,0)→(ℤ,0)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute a smash product and a cokernel with the specified basepoints”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/062.pointed-set`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `063.iso` (n↦n+1 is an isomorphism (ℤ,0)→(ℤ,1)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U314: T28007
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28007 id = "T28007"
    order = 67
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20036", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20037", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.206. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.206. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20045 uses T20063; T20046 uses T20066."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28007 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U46: T20045
Paths: backends/*_pointed_sets.py, leaves.json, audits/062-pointed-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20045 id = "T20045"
    order = 68
    prerequisites = ["T28007"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a smash product and a cokernel with the specified basepoints (`062.pointed-set`). Role: leaf. Items: `062.pointed-set` (Sage: PointedSets), `062.zero-object` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [062-pointed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/062-pointed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_pointed_sets.py` and `backends/python_pointed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_pointed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/062-pointed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/062-pointed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U47: T20046
Paths: backends/*_core_pointed_sets.py, leaves.json, audits/063-core-pointed-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20046 id = "T20046"
    order = 69
    prerequisites = ["T28007"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a smash product and a cokernel with the specified basepoints (`063.iso`). Role: leaf. Items: `063.iso` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [063-core-pointed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/063-core-pointed-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_pointed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_pointed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/063-core-pointed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/063-core-pointed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.41: Check the product and exponential adjunction by composing natural transformations
Deliverable: A caller can run `064.product-exponential-adjunction` (ε(h,a) for h=(n↦n²), a=3 is 9) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Check the product and exponential adjunction by composing natural transformations”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/064.product-exponential-adjunction`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U48: T20047
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20047 id = "T20047"
    order = 70
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20039", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.41. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.41. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20048 uses T20069; T20049 uses T20069, T20070."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20047 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U49: T20048
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20048 id = "T20048"
    order = 71
    prerequisites = ["T20047"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to check the product and exponential adjunction by composing natural transformations (`064.functor`). Role: leaf. Items: `064.functor` (CAP: CapFunctor), `064.transformation` (CAP: NaturalTransformation), `064.evaluate` (CAP: ApplyFunctor ApplyNaturalTransformation), `064.compose` (CAP: PreCompose). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U50: T20049
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20049 id = "T20049"
    order = 72
    prerequisites = ["T20047"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to check the product and exponential adjunction by composing natural transformations (`064.product-exponential-adjunction`). Role: leaf. Items: `064.vertical-composite` (CAP: NaturalTransformation), `064.horizontal-composite` (CAP: HorizontalPreComposeNaturalTransformationWithFunctor …), `064.product-exponential-adjunction` (CAP: CartesianLeftEvaluationMorphism CartesianLeftCoevaluationMorphism), `064.powerset-functors` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py` and `backends/sage_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.42: Compare power sets by cardinality and distinguish strict inequalities from mutual injections
Deliverable: A caller can run `004.order` (2≤ℵ₀≤2^ℵ₀) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare power sets by cardinality and distinguish strict inequalities from mutual injections”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/004.order`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U52: T20051
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20051 id = "T20051"
    order = 73
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20042", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.42. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.42. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20052 uses T20074."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20051 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U53: T20052
Paths: backends/*_cardinalities.py, leaves.json, audits/004-cardinalities.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20052 id = "T20052"
    order = 74
    prerequisites = ["T20051"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare power sets by cardinality and distinguish strict inequalities from mutual injections. Role: leaf. Items: `004.order` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [004-cardinalities](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/004-cardinalities.md) names the domain and the method. Answer the requests of each item in `backends/python_cardinalities.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cardinalities.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/004-cardinalities.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/004-cardinalities.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.43: Transport a chosen enumeration, reverse it and compute the induced order
Deliverable: A caller can run `046.induced-order` (in ℤ with 0,−1,1,… one has −1 <_e 1 <_e −2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Transport a chosen enumeration, reverse it and compute the induced order”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/046.induced-order`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `002.reversal` (rev_4(0)=3, and it is an even permutation with 2 transpositions). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U63: T20062
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20062 id = "T20062"
    order = 75
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20044", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20045", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20051", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.43. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.43. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20054 uses T20078, T20079; T20056 uses T20081; T20063 uses T20094."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20062 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U55: T20054
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20054 id = "T20054"
    order = 76
    prerequisites = ["T20062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport a chosen enumeration, reverse it and compute the induced order (`046.to-list`). Role: leaf. Items: `046.to-list` (Sage: list tuple), `046.from-encoding` (GAP: EnumeratorByFunctions), `046.realized-positions` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_enumerated_sets.py`, `backends/gap_enumerated_sets.py` and `backends/python_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U57: T20056
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20056 id = "T20056"
    order = 77
    prerequisites = ["T20062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport a chosen enumeration, reverse it and compute the induced order (`046.induced-order`). Role: leaf. Items: `046.induced-order` (Sage: le). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U64: T20063
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20063 id = "T20063"
    order = 78
    prerequisites = ["T20062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport a chosen enumeration, reverse it and compute the induced order (`002.reversal`). Role: leaf. Items: `002.reversal` (GAP: Reversed). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.409: Traverse finite and countable products, words and their images without omissions
Deliverable: A caller can run `046.box-traversal` (ℕ²: 0..4 ↦ (0,0),(0,1),(1,0),(1,1),(0,2)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Traverse finite and countable products, words and their images without omissions”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/046.box-traversal`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `046.word-traversal` (ℕ*: (),(0),(1),(0,0),(2),(0,1),(1,0),(0,0,0)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U54: T20053
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20053 id = "T20053"
    order = 79
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29012", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.409. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.409. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29011 uses T29017; T20055 uses T20080, T29018."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20053 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U351: T29011
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29011 id = "T29011"
    order = 80
    prerequisites = ["T20053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to traverse finite and countable products, words and their images without omissions (`046.subset-traversal`). Role: leaf. Items: `046.subset-traversal` (Sage: ConditionSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_enumerated_sets.py`, `backends/gap_enumerated_sets.py` and `backends/python_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U56: T20055
Paths: backends/*_enumerated_sets.py, leaves.json, audits/046-enumerated-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20055 id = "T20055"
    order = 81
    prerequisites = ["T20053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to traverse finite and countable products, words and their images without omissions (`046.box-traversal`). Role: leaf. Items: `046.box-traversal` (Haskell universe: box order not provided, diagonal order only diagonals), `046.coproduct-traversal` (Sage: DisjointUnionEnumeratedSets), `046.word-traversal` (Sage: Compositions), `046.finite-subsets-traversal` (Sage: Subsets). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [046-enumerated-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/046-enumerated-sets.md) names the domain and the method. Answer the requests of each item in `backends/haskell_enumerated_sets.py` and `backends/sage_enumerated_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/046-enumerated-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/046-enumerated-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.44: Identify which maps preserve an enumeration and count the monotone maps
Deliverable: A caller can run `067.count-monotone-maps` (|Hom([2],[3])|=6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Identify which maps preserve an enumeration and count the monotone maps”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/067.count-monotone-maps`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U59: T20058
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20058 id = "T20058"
    order = 82
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20048", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.44. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.44. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20059 uses T20086."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20058 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U60: T20059
Paths: backends/*_enumerated_monotone_sets.py, leaves.json, audits/067-enumerated-monotone-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20059 id = "T20059"
    order = 83
    prerequisites = ["T20058"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to identify which maps preserve an enumeration and count the monotone maps. Role: leaf. Items: `067.monotone-map` (own algorithm), `067.count-monotone-maps` (Sage: IntegerVectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [067-enumerated-monotone-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/067-enumerated-monotone-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_enumerated_monotone_sets.py` and `backends/sage_enumerated_monotone_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_enumerated_monotone_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/067-enumerated-monotone-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/067-enumerated-monotone-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.410: Recover countability and explicit enumerations of limits and countable colimits
Deliverable: A caller can run `045.finite-limits` (the equalizer of two maps ℤ→ℤ is countable) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover countability and explicit enumerations of limits and countable colimits”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/045.finite-limits`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U380: T29040
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29040 id = "T29040"
    order = 84
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20046", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.410. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.410. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20057 uses T20082."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29040 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U58: T20057
Paths: backends/*_countable_sets.py, leaves.json, audits/045-countable-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20057 id = "T20057"
    order = 85
    prerequisites = ["T29040"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover countability and explicit enumerations of limits and countable colimits. Role: leaf. Items: `045.finite-limits` (own algorithm), `045.countable-colimits` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [045-countable-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/045-countable-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_countable_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_countable_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/045-countable-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/045-countable-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.207: Enumerate a generated subset and semidecide membership from a listing
Deliverable: A caller can run `listed-sets.semi-decide-member` (for A={squares}, both A and its complement in ℕ are listed, and 10∉A is found) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Enumerate a generated subset and semidecide membership from a listing”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/listed-sets.semi-decide-member`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U315: T28008
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28008 id = "T28008"
    order = 86
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20049", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.207. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.207. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20060 uses T20089, T20090; T20061 uses T20090, T20091."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28008 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U61: T20060
Paths: backends/*_listed_sets.py, leaves.json, audits/listed-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20060 id = "T20060"
    order = 87
    prerequisites = ["T28008"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to enumerate a generated subset and semidecide membership from a listing (`listed-sets.semi-decide-member`). Role: leaf. Items: `listed-sets.listing` (Sage: RecursivelyEnumeratedSet), `listed-sets.from-enumeration` (own algorithm), `listed-sets.deduplicate` (Sage: EnumeratedSetFromIterator), `listed-sets.semi-decide-member` (Sage: __contains__). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [listed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/listed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_listed_sets.py` and `backends/python_listed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_listed_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/listed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/listed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U62: T20061
Paths: backends/*_listed_sets.py, leaves.json, audits/listed-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20061 id = "T20061"
    order = 88
    prerequisites = ["T28008"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to enumerate a generated subset and semidecide membership from a listing (`listed-sets.image`). Role: leaf. Items: `listed-sets.image` (Sage: ImageSubobject), `listed-sets.countable-coproduct` (Haskell universe: diagonal), `listed-sets.pullback` (Sage: ConditionSet). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [listed-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/listed-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_listed_sets.py` and `backends/haskell_listed_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_listed_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/listed-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/listed-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.46: Recover the quotient and equivalence classes of a surjection
Deliverable: A caller can run `073.from-surjection` (ℤ→ℤ/5) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the quotient and equivalence classes of a surjection”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/073.from-surjection`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U65: T20064
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20064 id = "T20064"
    order = 89
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20053", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.46. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.46. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20065 uses T20098, T20099; T20066 uses T20099."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20064 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U66: T20065
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20065 id = "T20065"
    order = 90
    prerequisites = ["T20064"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the quotient and equivalence classes of a surjection (`073.from-surjection`). Role: leaf. Items: `073.from-surjection` (GAP: IsSurjective), `073.from-relation` (Sage: DisjointSet), `073.inclusion-to-arrows` (own algorithm), `073.descend` (CAP: UniversalMorphismFromCoequalizer). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_sets.py`, `backends/sage_quotients_sets.py` and `backends/python_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U67: T20066
Paths: backends/*_quotients_sets.py, leaves.json, audits/073-quotients-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20066 id = "T20066"
    order = 91
    prerequisites = ["T20064"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the quotient and equivalence classes of a surjection (`073.kernel-pair`). Role: leaf. Items: `073.kernel-pair` (GAP: EquivalenceRelationByRelation from a supplied relation), `073.class` (Sage: root_to_elements_dict), `073.equivalent` (Sage: find). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [073-quotients-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/073-quotients-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_sets.py` and `backends/sage_quotients_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/073-quotients-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/073-quotients-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.411: Compose relations and test the properties of the composite
Deliverable: A caller can run `relations-sets.compose` ("parent of"∘"parent of"="grandparent of") in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compose relations and test the properties of the composite”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/relations-sets.compose`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `relations-sets.properties` (| on ℕ is a partial order). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U381: T29041
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29041 id = "T29041"
    order = 92
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20054", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.411. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.411. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20067 uses T20101; T20068 uses T20101."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29041 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U68: T20067
Paths: backends/*_relations_sets.py, leaves.json, audits/relations-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20067 id = "T20067"
    order = 93
    prerequisites = ["T29041"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compose relations and test the properties of the composite (`relations-sets.compose`). Role: leaf. Items: `relations-sets.relation` (GAP: BinaryRelationByElements BinaryRelationOnPoints), `relations-sets.compose` (GAP: CompositionMapping), `relations-sets.converse` (GAP: InverseGeneralMapping), `relations-sets.graph` (GAP: UnderlyingRelation IsMapping IsSingleValued IsTotal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [relations-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/relations-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_relations_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_relations_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/relations-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/relations-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U69: T20068
Paths: backends/*_relations_sets.py, leaves.json, audits/relations-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20068 id = "T20068"
    order = 94
    prerequisites = ["T29041"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compose relations and test the properties of the composite (`relations-sets.properties`). Role: leaf. Items: `relations-sets.properties` (GAP: IsReflexiveBinaryRelation IsSymmetricBinaryRelation IsTransitiveBinaryRelation …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [relations-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/relations-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_relations_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_relations_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/relations-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/relations-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.47: Recover the domain of a partial map from its graph and its pointed extension
Deliverable: A caller can run `partial-maps-sets.domain-of-definition` (dom(√ on ℤ with values in ℤ)={squares}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the domain of a partial map from its graph and its pointed extension”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/partial-maps-sets.domain-of-definition`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U70: T20069
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20069 id = "T20069"
    order = 95
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20056", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.47. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.47. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20070 uses T20104; T20071 uses T20104."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20069 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U71: T20070
Paths: backends/*_partial_maps_sets.py, leaves.json, audits/partial-maps-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20070 id = "T20070"
    order = 96
    prerequisites = ["T20069"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the domain of a partial map from its graph and its pointed extension (`partial-maps-sets.domain-of-definition`). Role: leaf. Items: `partial-maps-sets.map` (Sage: SetsWithPartialMaps), `partial-maps-sets.compose` (GAP: CompositionMapping), `partial-maps-sets.domain-of-definition` (GAP: PreImagesRange), `partial-maps-sets.to-pointed` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [partial-maps-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/partial-maps-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_maps_sets.py`, `backends/gap_partial_maps_sets.py` and `backends/python_partial_maps_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_maps_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/partial-maps-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/partial-maps-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U72: T20071
Paths: backends/*_partial_maps_sets.py, leaves.json, audits/partial-maps-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20071 id = "T20071"
    order = 97
    prerequisites = ["T20069"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the domain of a partial map from its graph and its pointed extension (`partial-maps-sets.from-pointed`). Role: leaf. Items: `partial-maps-sets.from-pointed` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [partial-maps-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/partial-maps-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_maps_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_maps_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/partial-maps-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/partial-maps-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.208: Compute a pointwise colimit and its induced maps for set diagrams
Deliverable: A caller can run `diagrams-sets.colimit-functor` (for J=Bℤ/2 it gives the set of orbits) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute a pointwise colimit and its induced maps for set diagrams”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/diagrams-sets.colimit-functor`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `diagrams-sets.pointwise-limits-and-colimits` (the pullback of two transformations has value the pullback at j), `categories.underlying-quiver` (Paths of one vertex with one loop is Bℕ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U316: T28009
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28009 id = "T28009"
    order = 98
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20057", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20058", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.208. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.208. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20072 uses T20107; T20073 uses T20108."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28009 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U73: T20072
Paths: backends/*_categories.py, leaves.json, audits/categories.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20072 id = "T20072"
    order = 99
    prerequisites = ["T28009"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a pointwise colimit and its induced maps for set diagrams (`categories.underlying-quiver`). Role: leaf. Items: `categories.underlying-quiver` (SymPy: Diagram composites of named morphisms). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [categories](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/categories.md) names the domain and the method. Answer the requests of each item in `backends/sympy_categories.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_categories.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/categories.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/categories.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U74: T20073
Paths: backends/*_diagrams_sets.py, leaves.json, audits/diagrams-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20073 id = "T20073"
    order = 100
    prerequisites = ["T28009"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a pointwise colimit and its induced maps for set diagrams (`diagrams-sets.colimit-functor`). Role: leaf. Items: `diagrams-sets.diagram` (CAP: CapFunctor), `diagrams-sets.pointwise-limits-and-colimits` (own algorithm), `diagrams-sets.limit-functor` (own algorithm), `diagrams-sets.colimit-functor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [diagrams-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/diagrams-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_diagrams_sets.py` and `backends/python_diagrams_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_diagrams_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/diagrams-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/diagrams-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.408: Apply list reversal as a natural transformation of the list functor
Deliverable: A caller can run `064.list-functor` (μ(((0),(1,1)))=(0,1,1)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Apply list reversal as a natural transformation of the list functor”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/064.list-functor`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `064.list-reversal` (rev(0,1,1)=(1,1,0)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U382: T29042
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29042 id = "T29042"
    order = 101
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20040", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.408. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.408. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20050 uses T29016, T20071."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29042 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U51: T20050
Paths: backends/*_endofunctors_sets.py, leaves.json, audits/064-endofunctors-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20050 id = "T20050"
    order = 102
    prerequisites = ["T29042"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to apply list reversal as a natural transformation of the list functor. Role: leaf. Items: `064.monad` (CAP: NaturalTransformation), `064.list-functor` (Sage: FiniteWords), `064.list-reversal` (GAP: Reversed). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [064-endofunctors-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/064-endofunctors-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_endofunctors_sets.py` and `backends/sage_endofunctors_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endofunctors_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/064-endofunctors-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/064-endofunctors-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.50: Generate a preorder, pass to its poset and recognize a Galois connection
Deliverable: A caller can run `preorders.generated-preorder` (generated by 1R2, 2R3 on {1,2,3}: 1 ≤ 3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Generate a preorder, pass to its poset and recognize a Galois connection”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/preorders.generated-preorder`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `preorders.antisymmetrization` (for divisibility on ℤ, the classes are {±n}, so P/~ ≅ (ℕ,∣)), `preorders.galois-connection` (ℤ ⊂ ℝ with floor: n ≤ ⌊x⌋ ⇔ n ≤ x). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U75: T20074
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20074 id = "T20074"
    order = 103
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20060", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20061", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.50. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.50. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20075 uses T20115; T20076 uses T20115, T20116; T20077 uses T20116, T20117."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20074 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U76: T20075
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20075 id = "T20075"
    order = 104
    prerequisites = ["T20074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to generate a preorder, pass to its poset and recognize a Galois connection (`preorders.generated-preorder`). Role: leaf. Items: `preorders.generated-preorder` (GAP: TransitiveClosureBinaryRelation), `preorders.monotone-map` (Sage: FinitePosets.ParentMethods.is_poset_morphism), `preorders.forget-to-sets` (own algorithm), `preorders.discrete` (Sage: Poset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/gap_preorders.py`, `backends/sage_preorders.py` and `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U77: T20076
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20076 id = "T20076"
    order = 105
    prerequisites = ["T20074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to generate a preorder, pass to its poset and recognize a Galois connection (`preorders.limit`). Role: leaf. Items: `preorders.limit` (own algorithm), `preorders.colimit` (own algorithm), `preorders.hom-preorder` (own algorithm), `preorders.dual` (Sage: FinitePoset.dual). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/python_preorders.py` and `backends/sage_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U78: T20077
Paths: backends/*_preorders.py, leaves.json, audits/preorders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20077 id = "T20077"
    order = 106
    prerequisites = ["T20074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to generate a preorder, pass to its poset and recognize a Galois connection (`preorders.antisymmetrization`). Role: leaf. Items: `preorders.antisymmetrization` (Sage: DiGraph.strongly_connected_components_digraph), `preorders.galois-connection` (own algorithm), `preorders.isomorphism` (Sage: FinitePoset.is_isomorphic), `preorders.is-total` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [preorders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/preorders.md) names the domain and the method. Answer the requests of each item in `backends/sage_preorders.py` and `backends/python_preorders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_preorders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/preorders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/preorders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.51: Construct and compare monotone maps on limits and colimits of posets
Deliverable: A caller can run `008.strict-order-equivalence` (the strict relation {(1,2)} on {1,2} corresponds to the 2-chain) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct and compare monotone maps on limits and colimits of posets”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/008.strict-order-equivalence`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U79: T20078
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20078 id = "T20078"
    order = 107
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20063", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.51. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.51. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20079 uses T20120, T20121; T20080 uses T20121."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20078 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U80: T20079
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20079 id = "T20079"
    order = 108
    prerequisites = ["T20078"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct and compare monotone maps on limits and colimits of posets (`008.strict-order-equivalence`). Role: leaf. Items: `008.discrete` (Sage: Poset with an empty relation list), `008.le` (Sage: Posets.ParentMethods.le, ge), `008.lt` (Sage: Posets.ParentMethods.lt, gt), `008.strict-order-equivalence` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py` and `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U81: T20080
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20080 id = "T20080"
    order = 109
    prerequisites = ["T20078"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct and compare monotone maps on limits and colimits of posets (`008.limit`). Role: leaf. Items: `008.limit` (own algorithm), `008.coproduct` (Sage: FinitePoset.disjoint_union). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.412: Recover the order induced on a subset and compute its ideals and intervals
Deliverable: A caller can run `008.is-induced-subposet` (the chain {1,6} in divisors of 6 is induced) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the order induced on a subset and compute its ideals and intervals”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/008.is-induced-subposet`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `008.generated-lower-set` (↓{4,6} = {1,2,3,4,6} in divisors of 12). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U383: T29043
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29043 id = "T29043"
    order = 110
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29013", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20064", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.412. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.412. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29012 uses T29019; T20081 uses T29019, T20123; T20082 uses T20123."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29043 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U352: T29012
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29012 id = "T29012"
    order = 111
    prerequisites = ["T29043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the order induced on a subset and compute its ideals and intervals (`008.subposet`). Role: leaf. Items: `008.subposet` (Sage: FinitePoset.subposet), `008.embedding` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U82: T20081
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20081 id = "T20081"
    order = 112
    prerequisites = ["T29043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the order induced on a subset and compute its ideals and intervals (`008.is-induced-subposet`). Role: leaf. Items: `008.is-induced-subposet` (Sage: FinitePoset.is_induced_subposet), `008.isomorphism` (Sage: FinitePoset.is_isomorphic), `008.transport` (Sage: FinitePoset.relabel, canonical_label), `008.lower-sets` (Sage: Posets.ParentMethods.is_order_ideal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U83: T20082
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20082 id = "T20082"
    order = 113
    prerequisites = ["T29043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the order induced on a subset and compute its ideals and intervals (`008.generated-lower-set`). Role: leaf. Items: `008.principal-ideal` (Sage: Posets.ParentMethods.principal_order_ideal, principal_order_filter), `008.generated-lower-set` (Sage: Posets.ParentMethods.order_ideal, order_filter, directed_subset), `008.interval` (Sage: FinitePoset.interval, open_interval). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.52: Find covers and suprema and test the lattice laws in a divisibility poset
Deliverable: A caller can run `008.supremum` (sup{4,6} = 12 in divisors of 12) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find covers and suprema and test the lattice laws in a divisibility poset”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/008.supremum`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `008.is-semilattice-or-lattice` ((ℕ_{>0},∣) is a lattice). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U84: T20083
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20083 id = "T20083"
    order = 114
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20066", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20067", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.52. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.52. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20084 uses T20126; T20085 uses T20126, T20127; T20086 uses T20127, T20128."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20083 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U85: T20084
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20084 id = "T20084"
    order = 115
    prerequisites = ["T20083"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find covers and suprema and test the lattice laws in a divisibility poset (`008.covers`). Role: leaf. Items: `008.covers` (Sage: FinitePoset.covers, cover_relations), `008.maximal-elements` (Sage: FinitePoset.maximal_elements, minimal_elements), `008.greatest-element` (Sage: FinitePoset.top, has_top, bottom, has_bottom), `008.upper-bounds` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_partial_orders.py` and `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U86: T20085
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20085 id = "T20085"
    order = 116
    prerequisites = ["T20083"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find covers and suprema and test the lattice laws in a divisibility poset (`008.supremum`). Role: leaf. Items: `008.supremum` (own algorithm), `008.is-chain` (Sage: Posets.ParentMethods.is_chain_of_poset), `008.is-antichain` (Sage: Posets.ParentMethods.is_antichain_of_poset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U87: T20086
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20086 id = "T20086"
    order = 117
    prerequisites = ["T20083"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find covers and suprema and test the lattice laws in a divisibility poset (`008.is-semilattice-or-lattice`). Role: leaf. Items: `008.is-well-founded` (own algorithm), `008.is-semilattice-or-lattice` (Sage: FinitePoset.is_join_semilattice, is_meet_semilattice), `008.divisibility-order` (Macaulay2: Posets::divisorPoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py`, `backends/sage_partial_orders.py` and `backends/macaulay2_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.213: Recognize when a multiplication table defines a semigroup
Deliverable: A caller can run `010.is-associative` (subtraction on ℤ/3 is not associative, addition is) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recognize when a multiplication table defines a semigroup”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.is-associative`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `011.semigroup` (the null semigroup on 3 elements has xyz=0 for all x,y,z). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U318: T28011
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28011 id = "T28011"
    order = 118
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20079", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20080", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.213. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.213. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20099 uses T20145; T20100 uses T20146."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28011 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U100: T20099
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20099 id = "T20099"
    order = 119
    prerequisites = ["T28011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize when a multiplication table defines a semigroup (`010.is-associative`). Role: leaf. Items: `010.magma` (GAP: MagmaByMultiplicationTable), `010.op` (GAP: Product), `010.is-associative` (GAP: IsAssociative). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U101: T20100
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20100 id = "T20100"
    order = 120
    prerequisites = ["T28011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize when a multiplication table defines a semigroup (`011.semigroup`). Role: leaf. Items: `011.semigroup` (GAP: SemigroupByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.413: Classify finite chains and construct their ordinal sums and products
Deliverable: A caller can run `009.finite-classification` ({5,2,9} ⊂ ℤ: 2↦0, 5↦1, 9↦2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify finite chains and construct their ordinal sums and products”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/009.finite-classification`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `008.lexicographic-sum` (over the 2-chain with Q₀ = Q₁ = 2-antichain: every (0,q) < (1,q′)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U384: T29044
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29044 id = "T29044"
    order = 121
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29014", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20068", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.413. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.413. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29013 uses T29020; T20087 uses T20129, T20130."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29044 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U353: T29013
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29013 id = "T29013"
    order = 122
    prerequisites = ["T29044"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finite chains and construct their ordinal sums and products (`008.lexicographic-sum`). Role: leaf. Items: `008.lexicographic-sum` (Sage: FinitePoset.lexicographic_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py` and `backends/sage_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U88: T20087
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20087 id = "T20087"
    order = 123
    prerequisites = ["T29044"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finite chains and construct their ordinal sums and products (`009.finite-classification`). Role: leaf. Items: `009.finite-chain` (Macaulay2: Posets::chain), `009.finite-classification` (Sage: FinitePoset.sorted), `009.number-orders` (own algorithm), `009.limit` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/macaulay2_linear_orders.py`, `backends/sage_linear_orders.py` and `backends/python_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.53: Compare well orders by initial segments and construct their ordered products
Deliverable: A caller can run `065.least-element` (min{5,3,8} = 3 in ℕ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare well orders by initial segments and construct their ordered products”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/065.least-element`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `008.lexicographic-power` (in ℕ², (0,5) < (1,0) lexicographically). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U89: T20088
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20088 id = "T20088"
    order = 124
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20070", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20071", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.53. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.53. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20089 uses T20133; T20090 uses T20135."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20088 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U90: T20089
Paths: backends/*_well_ordered_sets.py, leaves.json, audits/065-well-ordered-sets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20089 id = "T20089"
    order = 125
    prerequisites = ["T20088"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare well orders by initial segments and construct their ordered products (`065.least-element`). Role: leaf. Items: `065.least-element` (own algorithm), `065.initial-segment` (own algorithm), `065.finite-and-omega-isomorphisms` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [065-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/065-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/065-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/065-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U91: T20090
Paths: backends/*_partial_orders.py, leaves.json, audits/008-partial-orders.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20090 id = "T20090"
    order = 126
    prerequisites = ["T20088"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare well orders by initial segments and construct their ordered products (`008.lexicographic-power`). Role: leaf. Items: `008.lexicographic-power` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [008-partial-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/008-partial-orders.md) names the domain and the method. Answer the requests of each item in `backends/python_partial_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_partial_orders.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/008-partial-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/008-partial-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.212: Extend a finite partial order and compare the resulting well orders up to isomorphism
Deliverable: A caller can run `linear-extensions.linear-extension` (1,2,3,6 for divisors of 6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Extend a finite partial order and compare the resulting well orders up to isomorphism”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/linear-extensions.linear-extension`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `066.core-isomorphism` (n ↦ 2n from ℕ to the even numbers), `finite-posets.is-finite` (divisors of 12). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U317: T28010
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28010 id = "T28010"
    order = 127
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20072", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20073", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20074", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.212. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.212. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20091 uses T20137; T20092 uses T20138; T20093 uses T20139."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28010 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U92: T20091
Paths: backends/*_finite_posets.py, leaves.json, audits/finite-posets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20091 id = "T20091"
    order = 128
    prerequisites = ["T28010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to extend a finite partial order and compare the resulting well orders up to isomorphism (`finite-posets.is-finite`). Role: leaf. Items: `finite-posets.is-finite` (own algorithm), `finite-posets.hasse-diagram` (Sage: FinitePoset.hasse_diagram, cover_relations_graph). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-posets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-posets.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_posets.py` and `backends/sage_finite_posets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_posets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-posets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-posets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U93: T20092
Paths: backends/*_linear_extensions.py, leaves.json, audits/linear-extensions.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20092 id = "T20092"
    order = 129
    prerequisites = ["T28010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to extend a finite partial order and compare the resulting well orders up to isomorphism (`linear-extensions.linear-extension`). Role: leaf. Items: `linear-extensions.linear-extension` (Sage: FinitePoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [linear-extensions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/linear-extensions.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_extensions.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_extensions.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/linear-extensions.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/linear-extensions.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U94: T20093
Paths: backends/*_core_well_ordered_sets.py, leaves.json, audits/066-core-well-ordered-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20093 id = "T20093"
    order = 130
    prerequisites = ["T28010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to extend a finite partial order and compare the resulting well orders up to isomorphism (`066.core-isomorphism`). Role: leaf. Items: `066.core-isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [066-core-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/066-core-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/066-core-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/066-core-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.54: Compute the order type, Cantor normal form and natural sum of ordinals
Deliverable: A caller can run `068.cantor-normal-form` ((ω+1)·2 = ω·2+1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the order type, Cantor normal form and natural sum of ordinals”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/068.cantor-normal-form`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `066.order-type` (type(ℕ ⊕ 1) = ω+1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U95: T20094
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20094 id = "T20094"
    order = 131
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20076", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20077", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20078", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.54. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.54. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20095 uses T20142; T20096 uses T20142, T20143; T20097 uses T20143; T20098 uses T20144."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20094 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U96: T20095
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20095 id = "T20095"
    order = 132
    prerequisites = ["T20094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the order type, Cantor normal form and natural sum of ordinals (`068.ordinal`). Role: leaf. Items: `068.ordinal` (SymPy: sympy.sets.ordinals.Ordinal, OmegaPower, OrdinalOmega), `068.le` (SymPy: sympy.sets.ordinals.Ordinal comparison operators), `068.supremum` (own algorithm), `068.cardinality` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U97: T20096
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20096 id = "T20096"
    order = 133
    prerequisites = ["T20094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the order type, Cantor normal form and natural sum of ordinals (`068.addition`). Role: leaf. Items: `068.addition` (SymPy: sympy.sets.ordinals.Ordinal addition), `068.multiplication` (SymPy: sympy.sets.ordinals.Ordinal multiplication), `068.exponentiation` (SymPy: sympy.sets.ordinals.Ordinal powers), `068.subtraction-and-division` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U98: T20097
Paths: backends/*_ordinals.py, leaves.json, audits/068-ordinals.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20097 id = "T20097"
    order = 134
    prerequisites = ["T20094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the order type, Cantor normal form and natural sum of ordinals (`068.cantor-normal-form`). Role: leaf. Items: `068.cantor-normal-form` (SymPy: sympy.sets.ordinals.Ordinal (stores this form)), `068.natural-sum` (own algorithm), `068.natural-product` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [068-ordinals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/068-ordinals.md) names the domain and the method. Answer the requests of each item in `backends/sympy_ordinals.py` and `backends/python_ordinals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordinals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/068-ordinals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/068-ordinals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U99: T20098
Paths: backends/*_core_well_ordered_sets.py, leaves.json, audits/066-core-well-ordered-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20098 id = "T20098"
    order = 135
    prerequisites = ["T20094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the order type, Cantor normal form and natural sum of ordinals (`066.order-type`). Role: leaf. Items: `066.order-type` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [066-core-well-ordered-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/066-core-well-ordered-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_core_well_ordered_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_well_ordered_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/066-core-well-ordered-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/066-core-well-ordered-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.55: Find lattice complements and compute Heyting implication under its hypotheses
Deliverable: A caller can run `bounded-lattices.complement` (an atom of M₃ has 2 complements) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find lattice complements and compute Heyting implication under its hypotheses”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/bounded-lattices.complement`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `heyting-algebras.implication` (in the 3-chain 0<a<1: a ⇒ 0 = 0), `bounded-posets.bounded-poset` (divisors of 12 with 0̂ = 1, 1̂ = 12). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U102: T20101
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20101 id = "T20101"
    order = 136
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20082", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20083", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20084", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20085", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20086", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20087", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20088", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.55. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.55. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20102 uses T20150; T20103 uses T20151; T20104 uses T20152; T20105 uses T20153; T20106 uses T20154; T20107 uses T20155; T20108 uses T20156."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20101 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U103: T20102
Paths: backends/*_bounded_posets.py, leaves.json, audits/bounded-posets.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20102 id = "T20102"
    order = 137
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`bounded-posets.bounded-poset`). Role: leaf. Items: `bounded-posets.bounded-poset` (own algorithm), `bounded-posets.with-bounds` (Sage: FinitePoset.with_bounds), `bounded-posets.is-complemented-pair` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bounded-posets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bounded-posets.md) names the domain and the method. Answer the requests of each item in `backends/python_bounded_posets.py` and `backends/sage_bounded_posets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bounded_posets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bounded-posets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bounded-posets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U104: T20103
Paths: backends/*_complete_lattices.py, leaves.json, audits/complete-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20103 id = "T20103"
    order = 138
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`complete-lattices.is-complete`). Role: leaf. Items: `complete-lattices.is-complete` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [complete-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/complete-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_complete_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_complete_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/complete-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/complete-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U105: T20104
Paths: backends/*_join_semilattices.py, leaves.json, audits/join-semilattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20104 id = "T20104"
    order = 139
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`join-semilattices.semilattice`). Role: leaf. Items: `join-semilattices.semilattice` (Sage: JoinSemilattice, FiniteJoinSemilattice, MeetSemilattice, FiniteMeetSemilattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [join-semilattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/join-semilattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_join_semilattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_join_semilattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/join-semilattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/join-semilattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U106: T20105
Paths: backends/*_order_lattices.py, leaves.json, audits/order-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20105 id = "T20105"
    order = 140
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`order-lattices.lattice`). Role: leaf. Items: `order-lattices.lattice` (Sage: LatticePoset, FiniteLatticePoset). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [order-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/order-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_order_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_order_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/order-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/order-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U107: T20106
Paths: backends/*_bounded_lattices.py, leaves.json, audits/bounded-lattices.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20106 id = "T20106"
    order = 141
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`bounded-lattices.complement`). Role: leaf. Items: `bounded-lattices.bounded-lattice` (own algorithm), `bounded-lattices.complement` (Sage: FiniteLatticePoset.complements), `bounded-lattices.is-complemented` (Sage: FiniteLatticePoset.is_complemented). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bounded-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bounded-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_bounded_lattices.py` and `backends/sage_bounded_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bounded_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bounded-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bounded-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U108: T20107
Paths: backends/*_distributive_lattices.py, leaves.json, audits/distributive-lattices.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20107 id = "T20107"
    order = 142
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`distributive-lattices.is-distributive`). Role: leaf. Items: `distributive-lattices.is-distributive` (Sage: FiniteLatticePoset.is_distributive). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [distributive-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/distributive-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_distributive_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_distributive_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/distributive-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/distributive-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U109: T20108
Paths: backends/*_heyting_algebras.py, leaves.json, audits/heyting-algebras.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20108 id = "T20108"
    order = 143
    prerequisites = ["T20101"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find lattice complements and compute Heyting implication under its hypotheses (`heyting-algebras.implication`). Role: leaf. Items: `heyting-algebras.implication` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [heyting-algebras](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/heyting-algebras.md) names the domain and the method. Answer the requests of each item in `backends/python_heyting_algebras.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_heyting_algebras.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/heyting-algebras.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/heyting-algebras.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.56: Compute the Boolean algebra of a set from its subsets
Deliverable: A caller can run `006.to-boolean-algebras` (Hom([3],[2]) corresponds to the 8 Boolean maps P([2])→P([3])) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the Boolean algebra of a set from its subsets”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/006.to-boolean-algebras`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `007.boolean-algebra` (divisors of 30). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U110: T20109
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20109 id = "T20109"
    order = 144
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20090", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20091", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.56. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.56. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20110 uses T20159; T20111 uses T20161."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20109 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U111: T20110
Paths: backends/*_boolean_algebras.py, leaves.json, audits/007-boolean-algebras.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20110 id = "T20110"
    order = 145
    prerequisites = ["T20109"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the Boolean algebra of a set from its subsets (`007.boolean-algebra`). Role: leaf. Items: `007.boolean-algebra` (own algorithm), `007.power-set` (Sage: posets.BooleanLattice for finite X), `007.complement` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [007-boolean-algebras](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/007-boolean-algebras.md) names the domain and the method. Answer the requests of each item in `backends/python_boolean_algebras.py` and `backends/sage_boolean_algebras.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_boolean_algebras.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/007-boolean-algebras.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/007-boolean-algebras.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U112: T20111
Paths: backends/*_subobjects_sets.py, leaves.json, audits/006-subobjects-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20111 id = "T20111"
    order = 146
    prerequisites = ["T20109"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the Boolean algebra of a set from its subsets (`006.to-boolean-algebras`). Role: leaf. Items: `006.to-boolean-algebras` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [006-subobjects-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/006-subobjects-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/006-subobjects-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/006-subobjects-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.214: Construct an endomorphism monoid and check compatibility of its order
Deliverable: A caller can run `002.endomorphism-monoid` (|End([3])|=27) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct an endomorphism monoid and check compatibility of its order”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/002.endomorphism-monoid`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `ordered-monoids.is-compatible` ((ℕ^n,+) componentwise), `unital-magmas.unital-magma` ((ℤ,·,1) is one). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U319: T28012
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28012 id = "T28012"
    order = 147
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20092", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20093", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20094", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20095", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.214. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.214. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20112 uses T20162; T20113 uses T20163; T20114 uses T20164; T20115 uses T20165."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28012 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U113: T20112
Paths: backends/*_unital_magmas.py, leaves.json, audits/unital-magmas.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20112 id = "T20112"
    order = 148
    prerequisites = ["T28012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct an endomorphism monoid and check compatibility of its order (`unital-magmas.unital-magma`). Role: leaf. Items: `unital-magmas.unital-magma` (GAP: MagmaWithOneByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unital-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unital-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_unital_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unital_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unital-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unital-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U114: T20113
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20113 id = "T20113"
    order = 149
    prerequisites = ["T28012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct an endomorphism monoid and check compatibility of its order (`012.monoid`). Role: leaf. Items: `012.monoid` (GAP: MonoidByMultiplicationTable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U115: T20114
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20114 id = "T20114"
    order = 150
    prerequisites = ["T28012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct an endomorphism monoid and check compatibility of its order (`002.endomorphism-monoid`). Role: leaf. Items: `002.endomorphism-monoid` (Sage: FiniteSetEndoMaps_N FiniteSetEndoMaps_Set). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U116: T20115
Paths: backends/*_ordered_monoids.py, leaves.json, audits/ordered-monoids.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20115 id = "T20115"
    order = 151
    prerequisites = ["T28012"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct an endomorphism monoid and check compatibility of its order (`ordered-monoids.is-compatible`). Role: leaf. Items: `ordered-monoids.is-compatible` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [ordered-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/ordered-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_ordered_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ordered_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/ordered-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/ordered-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.57: Compute the image of a magma homomorphism and its submagma structure
Deliverable: A caller can run `010.is-homomorphism` (the map ℤ/4→ℤ/2, x↦x mod 2, is additive) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the image of a magma homomorphism and its submagma structure”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.is-homomorphism`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U117: T20116
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20116 id = "T20116"
    order = 152
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20097", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.57. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.57. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20117 uses T20168; T20118 uses T20168, T20169."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20116 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U118: T20117
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20117 id = "T20117"
    order = 153
    prerequisites = ["T20116"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the image of a magma homomorphism and its submagma structure (`010.is-homomorphism`). Role: leaf. Items: `010.forget-to-sets` (own algorithm), `010.hom` (GAP: MagmaHomomorphismByFunctionNC), `010.hom-set` (own algorithm), `010.is-homomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/python_magmas.py` and `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U119: T20118
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20118 id = "T20118"
    order = 154
    prerequisites = ["T20116"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the image of a magma homomorphism and its submagma structure (`010.is-isomorphic`). Role: leaf. Items: `010.is-isomorphic` (GAP Semigroups: IsomorphismSemigroups), `010.submagma` (GAP: Submagma). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.414: Evaluate free magma terms modulo a generated congruence
Deliverable: A caller can run `010.quotient` ((ℤ,+)/(≡ mod 5) has 5 elements and [3][4]=[2]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate free magma terms modulo a generated congruence”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.quotient`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U385: T29045
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29045 id = "T29045"
    order = 155
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29015", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20098", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.414. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.414. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29014 uses T29021, T20170; T20119 uses T20170; T20120 uses T20170, T20171."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29045 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U354: T29014
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29014 id = "T29014"
    order = 156
    prerequisites = ["T29045"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate free magma terms modulo a generated congruence (`010.congruence`). Role: leaf. Items: `010.congruence` (GAP: MagmaCongruenceByGeneratingPairs), `010.generated-congruence` (GAP: MagmaCongruenceByGeneratingPairs). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U120: T20119
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20119 id = "T20119"
    order = 157
    prerequisites = ["T29045"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate free magma terms modulo a generated congruence (`010.quotient`). Role: leaf. Items: `010.quotient` (GAP: NaturalHomomorphismByNormalSubgroup), `010.kernel-congruence` (own algorithm), `010.coequalizer` (own algorithm), `010.free-magma` (GAP: FreeMagma). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py` and `backends/python_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U121: T20120
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20120 id = "T20120"
    order = 158
    prerequisites = ["T29045"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate free magma terms modulo a generated congruence (`010.free-adjunction`). Role: leaf. Items: `010.free-adjunction` (GAP: MappedWord), `010.generated-submagma` (GAP: Submagma). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.58: Recover units, idempotents and centralizers from a multiplication table
Deliverable: A caller can run `010.centralizer` (C_{S₃}((123))=A₃) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover units, idempotents and centralizers from a multiplication table”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/010.centralizer`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U122: T20121
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20121 id = "T20121"
    order = 159
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20100", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.58. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.58. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20122 uses T20174; T20123 uses T20174, T20175."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20121 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U123: T20122
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20122 id = "T20122"
    order = 160
    prerequisites = ["T20121"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover units, idempotents and centralizers from a multiplication table (`010.finitely-generated`). Role: leaf. Items: `010.finitely-generated` (GAP: IsFinitelyGeneratedMagma), `010.opposite` (GAP Semigroups: DualSemigroup), `010.is-commutative` (Sage: is_commutative), `010.has-unit` (GAP: MultiplicativeNeutralElement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas.py` and `backends/sage_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U124: T20123
Paths: backends/*_magmas.py, leaves.json, audits/010-magmas.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20123 id = "T20123"
    order = 161
    prerequisites = ["T20121"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover units, idempotents and centralizers from a multiplication table (`010.centralizer`). Role: leaf. Items: `010.idempotents` (Sage: idempotents), `010.center` (GAP: Centre), `010.centralizer` (GAP: Centralizer). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [010-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/010-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_magmas.py` and `backends/gap_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/010-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/010-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.415: Adjoin a unit to a magma and compute quotients that preserve it
Deliverable: A caller can run `unital-magmas.one` (one(M₂(ℤ),·)= identity matrix) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Adjoin a unit to a magma and compute quotients that preserve it”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/unital-magmas.one`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U386: T29046
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29046 id = "T29046"
    order = 162
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20101", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.415. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.415. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20124 uses T20176."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29046 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U125: T20124
Paths: backends/*_unital_magmas.py, leaves.json, audits/unital-magmas.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20124 id = "T20124"
    order = 163
    prerequisites = ["T29046"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to adjoin a unit to a magma and compute quotients that preserve it. Role: leaf. Items: `unital-magmas.one` (Sage: one). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unital-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unital-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_unital_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unital_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unital-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unital-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.59: Compute products of words in a semigroup and compare their principal ideals
Deliverable: A caller can run `011.green-preorders` (in the transformation monoid of {1,2}, the constant maps are ≤_J-minimal) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute products of words in a semigroup and compare their principal ideals”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/011.green-preorders`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U126: T20125
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20125 id = "T20125"
    order = 164
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20103", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.59. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.59. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20126 uses T20180, T20181; T20127 uses T20181."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20125 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U127: T20126
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20126 id = "T20126"
    order = 165
    prerequisites = ["T20125"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute products of words in a semigroup and compare their principal ideals (`011.forget-to-magmas`). Role: leaf. Items: `011.forget-to-magmas` (own algorithm), `011.free-semigroup` (GAP: FreeSemigroup), `011.free-adjunction` (own algorithm), `011.coproduct` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/python_semigroups.py` and `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U128: T20127
Paths: backends/*_semigroups.py, leaves.json, audits/011-semigroups.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20127 id = "T20127"
    order = 166
    prerequisites = ["T20125"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute products of words in a semigroup and compare their principal ideals (`011.green-preorders`). Role: leaf. Items: `011.ideal` (Sage: ideal), `011.green-preorders` (Sage: succ_generators), `011.natural-idempotent-order` (GAP Semigroups: NaturalPartialOrder). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [011-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/011-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/sage_semigroups.py` and `backends/gap_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/011-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/011-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.60: Evaluate words and their reversals in a unital monoid
Deliverable: A caller can run `012.free-adjunction` (the extension of a↦2,b↦3 to (ℤ,·) sends aba to 12) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate words and their reversals in a unital monoid”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/012.free-adjunction`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `012.reversal` (rev(ab)=ba). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U129: T20128
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20128 id = "T20128"
    order = 167
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20105", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.60. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.60. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20129 uses T20185."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20128 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U130: T20129
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20129 id = "T20129"
    order = 168
    prerequisites = ["T20128"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate words and their reversals in a unital monoid. Role: leaf. Items: `012.free-monoid` (Sage: FreeMonoid), `012.free-adjunction` (own algorithm), `012.word-letters` (Sage: support, leading_support, trailing_support), `012.reversal` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_monoids.py` and `backends/python_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.416: Determine how a monoid action factors through a quotient and compute element orders
Deliverable: A caller can run `012.order` (2 has order 4 in (ℤ/5)^×) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine how a monoid action factors through a quotient and compute element orders”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/012.order`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `012.action` (a (ℕ,+)-set is a set with a self-map). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U387: T29047
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29047 id = "T29047"
    order = 169
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29016", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20106", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.416. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.416. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20130 uses T29022; T20131 uses T20187."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29047 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U131: T20130
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20130 id = "T20130"
    order = 170
    prerequisites = ["T29047"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine how a monoid action factors through a quotient and compute element orders (`012.order`). Role: leaf. Items: `012.is-unit` (Sage: is_unit), `012.submonoid` (Sage: submonoid), `012.order` (Sage: multiplicative_order), `012.discrete-log` (Sage: discrete_log). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U132: T20131
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20131 id = "T20131"
    order = 171
    prerequisites = ["T29047"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine how a monoid action factors through a quotient and compute element orders (`012.action`). Role: leaf. Items: `012.coproduct` (GAP: FreeProduct), `012.endomorphism-monoid` (GAP: FullTransformationSemigroup), `012.action` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py` and `backends/python_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.64: Factor a group homomorphism through its kernel quotient and image
Deliverable: A caller can run `013.kernel` (ker(sign)=A₃) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Factor a group homomorphism through its kernel quotient and image”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/013.kernel`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U145: T20144
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20144 id = "T20144"
    order = 172
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20118", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20119", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.64. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.64. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20145 uses T20207; T20146 uses T20208; T20148 uses T20210."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20144 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U146: T20145
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20145 id = "T20145"
    order = 173
    prerequisites = ["T20144"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a group homomorphism through its kernel quotient and image (`013.group`). Role: leaf. Items: `013.group` (GAP: GroupByMultiplicationTable), `013.homomorphism` (Sage: GroupMorphismWithGensImages), `013.inverse` (Sage: inverse), `013.trivial-group` (Sage: is_trivial). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/gap_groups.py` and `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U147: T20146
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20146 id = "T20146"
    order = 174
    prerequisites = ["T20144"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a group homomorphism through its kernel quotient and image (`013.kernel`). Role: leaf. Items: `013.conjugation` (Sage: conjugate), `013.kernel` (Sage: kernel). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py` and `backends/gap_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U149: T20148
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20148 id = "T20148"
    order = 175
    prerequisites = ["T20144"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a group homomorphism through its kernel quotient and image (`013.hom-set`). Role: leaf. Items: `013.hom-set` (Sage: epimorphisms). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.417: Evaluate words, compute element orders and test cyclicity in a group
Deliverable: A caller can run `013.free-group-element-methods` (abab=(ab)² has root ab) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate words, compute element orders and test cyclicity in a group”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/013.free-group-element-methods`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `013.is-cyclic` (ℤ/2×ℤ/3 is cyclic). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U388: T29048
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29048 id = "T29048"
    order = 176
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29018", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T29019", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.417. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.417. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29016 uses T20209; T20147 uses T20209, T29024; T29017 uses T29024."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29048 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U356: T29016
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29016 id = "T29016"
    order = 177
    prerequisites = ["T29048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate words, compute element orders and test cyclicity in a group (`013.free-group`). Role: leaf. Items: `013.free-group` (Sage: FreeGroup, syllables), `013.free-adjunction` (GAP: GroupHomomorphismByImages). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py` and `backends/gap_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U148: T20147
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20147 id = "T20147"
    order = 178
    prerequisites = ["T29048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate words, compute element orders and test cyclicity in a group (`013.free-group-element-methods`). Role: leaf. Items: `013.free-group-element-methods` (GAP: ExponentSumWord), `013.commutator` (Sage: commutator), `013.exponent` (Sage: exponent), `013.torsion` (GAP polycyclic: TorsionSubgroup, IsTorsionFree). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/gap_groups.py` and `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U357: T29017
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29017 id = "T29017"
    order = 179
    prerequisites = ["T29048"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate words, compute element orders and test cyclicity in a group (`013.is-cyclic`). Role: leaf. Items: `013.is-cyclic` (Sage: is_cyclic). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.65: Recover the group of units of a monoid and its inversion map
Deliverable: A caller can run `012.units` ((ℤ/8,·)^×≅ℤ/2×ℤ/2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the group of units of a monoid and its inversion map”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/012.units`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `013.isomorphism` (S₃≅GL₂(𝔽₂)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U150: T20149
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20149 id = "T20149"
    order = 180
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20121", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20122", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.65. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.65. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20150 uses T20213; T20151 uses T20214."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20149 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U151: T20150
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20150 id = "T20150"
    order = 181
    prerequisites = ["T20149"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the group of units of a monoid and its inversion map (`013.isomorphism`). Role: leaf. Items: `013.isomorphism` (Sage: is_isomorphic, isomorphism_to). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U152: T20151
Paths: backends/*_monoids.py, leaves.json, audits/012-monoids.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20151 id = "T20151"
    order = 182
    prerequisites = ["T20149"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the group of units of a monoid and its inversion map (`012.units`). Role: leaf. Items: `012.units` (GAP: Units). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [012-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/012-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/012-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/012-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.61: Compute finite sums and progressions by folding an additive operation
Deliverable: A caller can run `014.additive-magma` ((ℤ,+) and (ℤ,−)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute finite sums and progressions by folding an additive operation”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/014.additive-magma`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `015.additive-semigroup` ((ℤ_{>0},+)), `016.additive-monoid` ((ℕ,+,0)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U133: T20132
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20132 id = "T20132"
    order = 183
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20108", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20109", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20110", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.61. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.61. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20133 uses T20190; T20134 uses T20192; T20135 uses T20193."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20132 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U134: T20133
Paths: backends/*_additive_magmas.py, leaves.json, audits/014-additive-magmas.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20133 id = "T20133"
    order = 184
    prerequisites = ["T20132"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute finite sums and progressions by folding an additive operation (`014.additive-magma`). Role: leaf. Items: `014.additive-magma` (Sage: AdditiveMagmas, GAP declares additive magmas in lib/addmagma.gd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [014-additive-magmas](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/014-additive-magmas.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_magmas.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_magmas.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/014-additive-magmas.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/014-additive-magmas.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U135: T20134
Paths: backends/*_additive_semigroups.py, leaves.json, audits/015-additive-semigroups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20134 id = "T20134"
    order = 185
    prerequisites = ["T20132"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute finite sums and progressions by folding an additive operation (`015.additive-semigroup`). Role: leaf. Items: `015.additive-semigroup` (Sage: AdditiveSemigroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [015-additive-semigroups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/015-additive-semigroups.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_semigroups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_semigroups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/015-additive-semigroups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/015-additive-semigroups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U136: T20135
Paths: backends/*_additive_monoids.py, leaves.json, audits/016-additive-monoids.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20135 id = "T20135"
    order = 186
    prerequisites = ["T20132"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute finite sums and progressions by folding an additive operation (`016.additive-monoid`). Role: leaf. Items: `016.additive-monoid` (Sage: AdditiveMonoids), `016.multiplicative` (Sage: GroupExp). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [016-additive-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/016-additive-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/016-additive-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/016-additive-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.62: Evaluate unordered finite products and sums in commutative monoids
Deliverable: A caller can run `021.commutative-monoid` ((ℕ_{>0},·) is one) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate unordered finite products and sums in commutative monoids”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/021.commutative-monoid`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `018.additive-commutative-monoid` ((ℕ∪{∞},+)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U137: T20136
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20136 id = "T20136"
    order = 187
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20112", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20113", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.62. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.62. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20137 uses T20197, T20198; T20138 uses T20198; T20139 uses T20199."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20136 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U138: T20137
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20137 id = "T20137"
    order = 188
    prerequisites = ["T20136"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate unordered finite products and sums in commutative monoids (`021.commutative-monoid`). Role: leaf. Items: `021.commutative-monoid` (GAP: IsCommutative), `021.abelianization` (own algorithm), `021.free-commutative-monoid` (Sage: FreeAbelianMonoid), `021.biproduct` (Sage: CommutativeAdditiveGroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_commutative_monoids.py`, `backends/python_commutative_monoids.py` and `backends/sage_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U139: T20138
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20138 id = "T20138"
    order = 189
    prerequisites = ["T20136"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate unordered finite products and sums in commutative monoids (`021.hom-monoid`). Role: leaf. Items: `021.hom-monoid` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_monoids.py`, `backends/sage_commutative_monoids.py` and `backends/gap_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U140: T20139
Paths: backends/*_additive_commutative_monoids.py, leaves.json, audits/018-additive-commutative-monoids.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20139 id = "T20139"
    order = 190
    prerequisites = ["T20136"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate unordered finite products and sums in commutative monoids (`018.additive-commutative-monoid`). Role: leaf. Items: `018.additive-commutative-monoid` (Sage: CommutativeAdditiveMonoids). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [018-additive-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/018-additive-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_commutative_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/018-additive-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/018-additive-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.66: Find a generated subgroup, compute its index and choose coset representatives
Deliverable: A caller can run `040.membership` ((1234)∉A₄) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find a generated subgroup, compute its index and choose coset representatives”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/040.membership`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `040.cosets` (|S₃/⟨(12)⟩|=3), `040.transversal` ({1,(13),(23)} for ⟨(12)⟩ in S₃). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U153: T20152
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20152 id = "T20152"
    order = 191
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20124", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.66. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.66. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20153 uses T20217; T20154 uses T20218."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20152 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U154: T20153
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20153 id = "T20153"
    order = 192
    prerequisites = ["T20152"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find a generated subgroup, compute its index and choose coset representatives (`040.membership`). Role: leaf. Items: `040.subgroup` (Sage: subgroup, PermutationGroup_subgroup), `040.domain` (own algorithm), `040.membership` (Sage: is_subgroup), `040.image-preimage` (Sage: image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/python_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U155: T20154
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20154 id = "T20154"
    order = 193
    prerequisites = ["T20152"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find a generated subgroup, compute its index and choose coset representatives (`040.cosets`). Role: leaf. Items: `040.lattice` (Sage: intersection), `040.comparison` (Sage: is_subgroup), `040.cosets` (Sage: cosets), `040.transversal` (Sage: transversals). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.418: Compute normal quotients and the derived and lower central series of a group
Deliverable: A caller can run `040.quotient-functor` (S₄/A₄≅ℤ/2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute normal quotients and the derived and lower central series of a group”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/040.quotient-functor`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `040.derived-series` (S₄⊃A₄⊃V₄⊃1), `040.lower-central-series` (γ_2(S₃)=γ_3(S₃)=A₃). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U389: T29049
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29049 id = "T29049"
    order = 194
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20125", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.418. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.418. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20155 uses T20219; T20156 uses T20219."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29049 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U156: T20155
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20155 id = "T20155"
    order = 195
    prerequisites = ["T29049"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute normal quotients and the derived and lower central series of a group (`040.quotient-functor`). Role: leaf. Items: `040.normal-subgroup` (Sage: is_normal), `040.normal-closure` (GAP: NormalClosure, Core), `040.quotient-functor` (GAP: FactorGroup), `040.derived-subgroup` (Sage: commutator). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/gap_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U157: T20156
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20156 id = "T20156"
    order = 196
    prerequisites = ["T29049"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute normal quotients and the derived and lower central series of a group (`040.derived-series`). Role: leaf. Items: `040.derived-series` (Sage: derived_series), `040.lower-central-series` (Sage: lower_central_series). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.67: Find orbit representatives, compute stabilizers and test transitivity
Deliverable: A caller can run `074.orbit-stabilizer` (|S₄·1|=24/6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Find orbit representatives, compute stabilizers and test transitivity”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/074.orbit-stabilizer`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `074.canonical-representative` (the least vector for S_n on ℕ^n is the sorted one), `074.transitivity` (A₅ is 3-transitive on 5 points). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U158: T20157
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20157 id = "T20157"
    order = 197
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20127", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20128", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.67. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.67. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20158 uses T20222, T20223; T20159 uses T20223; T20160 uses T20224."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20157 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U159: T20158
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20158 id = "T20158"
    order = 198
    prerequisites = ["T20157"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find orbit representatives, compute stabilizers and test transitivity (`074.g-set`). Role: leaf. Items: `074.g-set` (Sage: PermutationGroup_action), `074.regular-action` (GAP: RegularActionHomomorphism), `074.orbits` (Sage: orbit, orbits), `074.restriction` (GAP: RestrictedPerm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py` and `backends/gap_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U160: T20159
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20159 id = "T20159"
    order = 199
    prerequisites = ["T20157"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find orbit representatives, compute stabilizers and test transitivity (`074.orbit-stabilizer`). Role: leaf. Items: `074.stabilizer` (Sage: stabilizer), `074.orbit-stabilizer` (GAP: OrbitStabilizer, OrbitStabilizerAlgorithm), `074.transporter` (Sage: representative_action), `074.canonical-representative` (Sage: canonical_relabeling). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py` and `backends/gap_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U161: T20160
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20160 id = "T20160"
    order = 200
    prerequisites = ["T20157"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to find orbit representatives, compute stabilizers and test transitivity (`074.transitivity`). Role: leaf. Items: `074.transitivity` (Sage: is_transitive, is_semi_regular, is_regular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.216: Classify conjugacy classes and test simplicity and solvability of standard groups
Deliverable: A caller can run `013.abelianization` (S_n^ab=ℤ/2 for n≥2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify conjugacy classes and test simplicity and solvability of standard groups”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/013.abelianization`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `013.is-conjugate` ((12)(34)~(13)(24) in A₄), `013.is-solvable` (S₄ has derived length 3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U321: T28014
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28014 id = "T28014"
    order = 201
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20129", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.216. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.216. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20161 uses T20225; T20162 uses T20225, T20226."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28014 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U162: T20161
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20161 id = "T20161"
    order = 202
    prerequisites = ["T28014"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify conjugacy classes and test simplicity and solvability of standard groups (`013.abelianization`). Role: leaf. Items: `013.standard-groups` (Sage: SymmetricGroup), `013.abelianization` (Sage: abelianization_map, abelian_invariants), `013.conjugacy-classes` (Sage: conjugacy_classes, conjugacy_classes_representatives), `013.is-conjugate` (Sage: are_conjugate, representative_action). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U163: T20162
Paths: backends/*_groups.py, leaves.json, audits/013-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20162 id = "T20162"
    order = 203
    prerequisites = ["T28014"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify conjugacy classes and test simplicity and solvability of standard groups (`013.is-solvable`). Role: leaf. Items: `013.is-simple` (Sage: is_simple), `013.is-solvable` (Sage: is_solvable). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [013-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/013-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/013-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/013-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.68: Compare torsors by equivariant bijections
Deliverable: A caller can run `086.iso-bitorsor` (linear orders on a 3-set form an S₃-torsor) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare torsors by equivariant bijections”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/086.iso-bitorsor`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U164: T20163
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20163 id = "T20163"
    order = 204
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20131", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.68. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.68. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20164 uses T20229."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20163 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U165: T20164
Paths: backends/*_torsors.py, leaves.json, audits/086-torsors.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20164 id = "T20164"
    order = 205
    prerequisites = ["T20163"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare torsors by equivariant bijections. Role: leaf. Items: `086.torsor` (GAP: IsRegular), `086.morphisms` (own algorithm), `086.iso-bitorsor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [086-torsors](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/086-torsors.md) names the domain and the method. Answer the requests of each item in `backends/gap_torsors.py` and `backends/python_torsors.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_torsors.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/086-torsors.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/086-torsors.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.217: Recover the automorphism group and its subgroup of inner automorphisms
Deliverable: A caller can run `024.automorphism-group` (Aut((ℤ/2)²)≅S₃) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the automorphism group and its subgroup of inner automorphisms”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/024.automorphism-group`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `024.inner-automorphisms` (Out(S₃)=1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U322: T28015
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28015 id = "T28015"
    order = 206
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20132", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.217. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.217. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20165 uses T20230."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28015 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U166: T20165
Paths: backends/*_core_groups.py, leaves.json, audits/024-core-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20165 id = "T20165"
    order = 207
    prerequisites = ["T28015"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the automorphism group and its subgroup of inner automorphisms. Role: leaf. Items: `024.isomorphism` (Sage: isomorphism_to), `024.automorphism-group` (Sage: automorphism_group), `024.endomorphism-monoid` (GAP: AllHomomorphismClasses), `024.inner-automorphisms` (GAP: InnerAutomorphismsAutomorphismGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [024-core-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/024-core-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_groups.py` and `backends/gap_core_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/024-core-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/024-core-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.419: Compute subgroup stabilizers and fixed points on coset spaces
Deliverable: A caller can run `074.cosets-as-g-sets` (Aut_G(G/1)≅G) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute subgroup stabilizers and fixed points on coset spaces”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/074.cosets-as-g-sets`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `074.fixed-points` (conjugation: U(G)^G=Z(G)), `040.conjugate-subgroups` (⟨(12)⟩~⟨(13)⟩ in S₃). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U390: T29050
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29050 id = "T29050"
    order = 208
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20133", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20134", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.419. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.419. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20166 uses T29025; T20167 uses T20233."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29050 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U167: T20166
Paths: backends/*_subobjects_groups.py, leaves.json, audits/040-subobjects-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20166 id = "T20166"
    order = 209
    prerequisites = ["T29050"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute subgroup stabilizers and fixed points on coset spaces (`040.conjugate-subgroups`). Role: leaf. Items: `040.conjugate-subgroups` (Sage: are_conjugate), `040.characteristic-subgroups` (GAP: IsCharacteristicSubgroup, CharacteristicSubgroups). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [040-subobjects-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/040-subobjects-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_subobjects_groups.py` and `backends/gap_subobjects_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/040-subobjects-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/040-subobjects-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U168: T20167
Paths: backends/*_group_actions_sets.py, leaves.json, audits/074-group-actions-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20167 id = "T20167"
    order = 210
    prerequisites = ["T29050"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute subgroup stabilizers and fixed points on coset spaces (`074.cosets-as-g-sets`). Role: leaf. Items: `074.cosets-as-g-sets` (GAP: FactorCosetAction), `074.fixed-points` (Sage: fixed_points). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [074-group-actions-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/074-group-actions-sets.md) names the domain and the method. Answer the requests of each item in `backends/gap_group_actions_sets.py` and `backends/sage_group_actions_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_group_actions_sets.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/074-group-actions-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/074-group-actions-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.69: Recognize exactness and compute kernels and cokernels of group homomorphisms
Deliverable: A caller can run `039.kernel` (for (id,q) the map 1→N) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recognize exactness and compute kernels and cokernels of group homomorphisms”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/039.kernel`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U169: T20168
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20168 id = "T20168"
    order = 211
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20136", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.69. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.69. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20169 uses T20236."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20168 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U170: T20169
Paths: backends/*_arrows_groups.py, leaves.json, audits/039-arrows-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20169 id = "T20169"
    order = 212
    prerequisites = ["T20168"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recognize exactness and compute kernels and cokernels of group homomorphisms. Role: leaf. Items: `039.arrow` (own algorithm), `039.kernel` (GAP: Kernel), `039.fibre` (Sage: lift), `039.image` (GAP: Image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [039-arrows-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/039-arrows-groups.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_groups.py`, `backends/gap_arrows_groups.py` and `backends/sage_arrows_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/039-arrows-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/039-arrows-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.218: Compute integer multiples and residue classes using the additive group laws
Deliverable: A caller can run `017.residue-groups` (|ℤ/12|=12) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute integer multiples and residue classes using the additive group laws”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/017.residue-groups`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U323: T28016
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28016 id = "T28016"
    order = 213
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20137", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.218. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.218. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20170 uses T20239, T20240."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28016 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U171: T20170
Paths: backends/*_additive_groups.py, leaves.json, audits/017-additive-groups.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20170 id = "T20170"
    order = 214
    prerequisites = ["T28016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute integer multiples and residue classes using the additive group laws. Role: leaf. Items: `017.additive-group` (Sage: AdditiveGroups), `017.multiplicative` (Sage: GroupExp), `017.residue-groups` (Sage: AdditiveAbelianGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [017-additive-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/017-additive-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_additive_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_additive_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/017-additive-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/017-additive-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.70: Recover torsion from homomorphisms of abelian groups
Deliverable: A caller can run `088.torsion-subgroup` (Tors(ℚ/ℤ)=ℚ/ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover torsion from homomorphisms of abelian groups”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/088.torsion-subgroup`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U172: T20171
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20171 id = "T20171"
    order = 215
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20139", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.70. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.70. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20172 uses T20243, T20244."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20171 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U173: T20172
Paths: backends/*_abelian_groups.py, leaves.json, audits/088-abelian-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20172 id = "T20172"
    order = 216
    prerequisites = ["T20171"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover torsion from homomorphisms of abelian groups. Role: leaf. Items: `088.abelian-group` (Sage: AbelianGroup), `088.torsion-subgroup` (Sage: torsion_subgroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [088-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/088-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/088-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/088-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.219: Compute the permutation action on subsets and classify its orbits
Deliverable: A caller can run `002.automorphism-group` (Aut(∅) and Aut([1]) are trivial, |Aut([4])|=24) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the permutation action on subsets and classify its orbits”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/002.automorphism-group`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U324: T28017
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28017 id = "T28017"
    order = 217
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20140", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.219. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.219. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20173 uses T20245."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28017 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U174: T20173
Paths: backends/*_core_sets.py, leaves.json, audits/002-core-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20173 id = "T20173"
    order = 218
    prerequisites = ["T28017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the permutation action on subsets and classify its orbits. Role: leaf. Items: `002.automorphism-group` (Sage: Permutations), `002.displacement` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [002-core-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/002-core-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_core_sets.py` and `backends/python_core_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/002-core-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/002-core-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.72: Determine which two-operation structures and laws descend to a quotient
Deliverable: A caller can run `069.is-distributive` ((max,+) on ℤ is distributive as (a,m)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine which two-operation structures and laws descend to a quotient”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/069.is-distributive`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `069.quotient` (The congruence on (ℤ,+,·) generated by 0~5 has 5 classes). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U176: T20175
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20175 id = "T20175"
    order = 219
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20143", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.72. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.72. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20176 uses T20250; T20177 uses T20251."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20175 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U177: T20176
Paths: backends/*_magmas_with_two_operations.py, leaves.json, audits/069-magmas-with-two-operations.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20176 id = "T20176"
    order = 220
    prerequisites = ["T20175"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which two-operation structures and laws descend to a quotient (`069.hom`). Role: leaf. Items: `069.hom` (GAP: IsRingHomomorphism), `069.additive-magma` (own algorithm), `069.multiplicative-magma` (own algorithm), `069.law-subcategories` (GAP: IsAssociative, IsCommutative). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [069-magmas-with-two-operations](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/069-magmas-with-two-operations.md) names the domain and the method. Answer the requests of each item in `backends/gap_magmas_with_two_operations.py` and `backends/python_magmas_with_two_operations.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas_with_two_operations.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/069-magmas-with-two-operations.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/069-magmas-with-two-operations.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U178: T20177
Paths: backends/*_magmas_with_two_operations.py, leaves.json, audits/069-magmas-with-two-operations.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20177 id = "T20177"
    order = 221
    prerequisites = ["T20175"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which two-operation structures and laws descend to a quotient (`069.is-distributive`). Role: leaf. Items: `069.is-distributive` (own algorithm), `069.opposite` (own algorithm), `069.generated-subobject` (own algorithm), `069.quotient` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [069-magmas-with-two-operations](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/069-magmas-with-two-operations.md) names the domain and the method. Answer the requests of each item in `backends/python_magmas_with_two_operations.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_magmas_with_two_operations.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/069-magmas-with-two-operations.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/069-magmas-with-two-operations.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.421: Compute an ideal quotient and a kernel in a ring without identity
Deliverable: A caller can run `nonunital-rings.ideal` (In 2ℤ the ideal generated by 4 is 4ℤ (contains 1·4 by addition)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute an ideal quotient and a kernel in a ring without identity”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/nonunital-rings.ideal`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `nonunital-rings.quotient` (2ℤ/8ℤ has 4 elements and 2·2=4). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U391: T29051
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29051 id = "T29051"
    order = 222
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20144", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.421. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.421. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20178 uses T20252; T20179 uses T20252, T20253."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29051 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U179: T20178
Paths: backends/*_nonunital_rings.py, leaves.json, audits/nonunital-rings.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20178 id = "T20178"
    order = 223
    prerequisites = ["T29051"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute an ideal quotient and a kernel in a ring without identity (`nonunital-rings.hom`). Role: leaf. Items: `nonunital-rings.hom` (GAP: IsRingHomomorphism, RingHomomorphismByImages), `nonunital-rings.additive-group` (GAP: AdditiveGroup), `nonunital-rings.multiplicative-semigroup` (own algorithm), `nonunital-rings.to-two-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [nonunital-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/nonunital-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_nonunital_rings.py` and `backends/python_nonunital_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_nonunital_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/nonunital-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/nonunital-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U180: T20179
Paths: backends/*_nonunital_rings.py, leaves.json, audits/nonunital-rings.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20179 id = "T20179"
    order = 224
    prerequisites = ["T29051"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute an ideal quotient and a kernel in a ring without identity (`nonunital-rings.ideal`). Role: leaf. Items: `nonunital-rings.has-unit` (GAP: One, MultiplicativeNeutralElement), `nonunital-rings.ideal` (GAP: TwoSidedIdealByGenerators, LeftIdealByGenerators, RightIdealByGenerators), `nonunital-rings.quotient` (GAP: NaturalHomomorphismByIdeal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [nonunital-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/nonunital-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_nonunital_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_nonunital_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/nonunital-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/nonunital-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.73: Evaluate semiring expressions after imposing a congruence
Deliverable: A caller can run `019.hom` (Reduction ℕ→ℤ/3 is a morphism with 5↦2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate semiring expressions after imposing a congruence”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/019.hom`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U181: T20180
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20180 id = "T20180"
    order = 225
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20146", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.73. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.73. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20181 uses T20256; T20182 uses T20256, T20257."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20180 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U182: T20181
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20181 id = "T20181"
    order = 226
    prerequisites = ["T20180"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate semiring expressions after imposing a congruence (`019.hom`). Role: leaf. Items: `019.hom` (AbstractAlgebra: hom), `019.additive-monoid` (own algorithm), `019.multiplicative-monoid` (own algorithm), `019.to-two-operations` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/oscar_semirings.py` and `backends/python_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U183: T20182
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20182 id = "T20182"
    order = 227
    prerequisites = ["T20180"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate semiring expressions after imposing a congruence (`019.naturals`). Role: leaf. Items: `019.naturals` (Sage: NonNegativeIntegerSemiring), `019.subsemiring-generated` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/sage_semirings.py`, `backends/python_semirings.py`, `backends/gap_semirings.py` and `backends/oscar_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.74: Determine which elements commute, are invertible or are nilpotent in a ring
Deliverable: A caller can run `020.nilpotent-elements` (6 is nilpotent of index 2 in ℤ/12 (36≡0)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine which elements commute, are invertible or are nilpotent in a ring”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.nilpotent-elements`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U185: T20184
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20184 id = "T20184"
    order = 228
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20149", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.74. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.74. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20185 uses T20261, T20262, T20263; T20186 uses T20263."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20184 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U186: T20185
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20185 id = "T20185"
    order = 229
    prerequisites = ["T20184"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which elements commute, are invertible or are nilpotent in a ring (`020.hom`). Role: leaf. Items: `020.hom` (Sage: RingHomomorphism_im_gens), `020.centralizer` (GAP: Centralizer, Centre), `020.is-commutative` (Sage: is_commutative), `020.regular-elements` (GAP: IsRegular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U187: T20186
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20186 id = "T20186"
    order = 230
    prerequisites = ["T20184"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which elements commute, are invertible or are nilpotent in a ring (`020.nilpotent-elements`). Role: leaf. Items: `020.nilpotent-elements` (AbstractAlgebra: is_nilpotent), `020.idempotents` (Sage: central_orthogonal_idempotents). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rings.py`, `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.422: Construct a matrix semiring and compare multiplication over tropical coefficients
Deliverable: A caller can run `019.matrix-semiring` (Over ℕ, [[1,1],[0,1]]³=[[1,3],[0,1]]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a matrix semiring and compare multiplication over tropical coefficients”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/019.matrix-semiring`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `019.tropical` (In T_min(ℤ), 3⊕5=3 and 3⊙5=8, and ∞⊙5=∞). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U392: T29052
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29052 id = "T29052"
    order = 231
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29020", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20147", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.422. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.422. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29018 uses T29026; T20183 uses T29026."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29052 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U358: T29018
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29018 id = "T29018"
    order = 232
    prerequisites = ["T29052"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a matrix semiring and compare multiplication over tropical coefficients (`019.matrix-semiring`). Role: leaf. Items: `019.monoid-semiring` (GAP: FreeMagmaRing, GroupRing), `019.matrix-semiring` (Oscar: tropical_semiring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/sage_semirings.py`, `backends/python_semirings.py`, `backends/gap_semirings.py` and `backends/oscar_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U184: T20183
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20183 id = "T20183"
    order = 233
    prerequisites = ["T29052"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a matrix semiring and compare multiplication over tropical coefficients (`019.tropical`). Role: leaf. Items: `019.tropical` (Sage: TropicalSemiring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/sage_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.423: Recover the image of a ring map from its kernel and transport its ideals
Deliverable: A caller can run `020.quotient` (M_2(ℤ)/M_2(2ℤ)≅M_2(F2), 16 elements) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the image of a ring map from its kernel and transport its ideals”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.quotient`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U393: T29053
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29053 id = "T29053"
    order = 234
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29021", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20150", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.423. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.423. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29019 uses T20264; T20187 uses T20264, T20265."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29053 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U359: T29019
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29019 id = "T29019"
    order = 235
    prerequisites = ["T29053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the image of a ring map from its kernel and transport its ideals (`020.two-sided-ideal`). Role: leaf. Items: `020.two-sided-ideal` (Sage: Ideal_nc), `020.two-sided-ideal-arithmetic` (GAP: ProductSpace, Intersection). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rings.py`, `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U188: T20187
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20187 id = "T20187"
    order = 236
    prerequisites = ["T29053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the image of a ring map from its kernel and transport its ideals (`020.quotient`). Role: leaf. Items: `020.quotient` (Sage: quo, quotient_ring, QuotientRing_nc), `020.product-decomposition` (GAP: DirectSumDecomposition), `020.injective-surjective` (Sage: is_surjective, is_injective), `020.inverse-morphism` (Sage: inverse, is_invertible, lift). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_rings.py` and `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.424: Construct presented rings and compute the ideals of a matrix ring
Deliverable: A caller can run `020.subring-generated` (In ℚ the subring generated by 1/2 contains 3/8) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct presented rings and compute the ideals of a matrix ring”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.subring-generated`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U394: T29054
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29054 id = "T29054"
    order = 237
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20152", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.424. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.424. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20189 uses T20269."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29054 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U190: T20189
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20189 id = "T20189"
    order = 238
    prerequisites = ["T29054"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct presented rings and compute the ideals of a matrix ring. Role: leaf. Items: `020.subring-generated` (GAP: Subring, RingWithOneByGenerators, ClosureRing). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py` and `backends/sage_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.221: Compute left and right division and the centre of a division ring
Deliverable: A caller can run `070.left-and-right-quotients` (In ℍ: i/j=−k and j∖i=k) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute left and right division and the centre of a division ring”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/070.left-and-right-quotients`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U326: T28019
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28019 id = "T28019"
    order = 239
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20155", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.221. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.221. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20192 uses T20273."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28019 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U193: T20192
Paths: backends/*_division_rings.py, leaves.json, audits/070-division-rings.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20192 id = "T20192"
    order = 240
    prerequisites = ["T28019"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute left and right division and the centre of a division ring. Role: leaf. Items: `070.is-division-ring` (Sage: is_field), `070.hom` (own algorithm), `070.left-and-right-quotients` (GAP: LeftQuotient). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [070-division-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/070-division-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_division_rings.py`, `backends/python_division_rings.py` and `backends/gap_division_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_division_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/070-division-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/070-division-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.75: Recover the integers by ring completion and compute characteristic by evaluation
Deliverable: A caller can run `019.ring-completion` (ℕ completes to ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the integers by ring completion and compute characteristic by evaluation”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/019.ring-completion`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `integer-ring.integers` (−7=(−1)·7), `integer-ring.random-integers` ([0,3): each value with probability 1/3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U189: T20188
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20188 id = "T20188"
    order = 241
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29022", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20153", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20154", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20158", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.75. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.75. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29020 uses T29029; T20190 uses T20271; T20191 uses T20272; T20195 uses T20278."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20188 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U360: T29020
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29020 id = "T29020"
    order = 242
    prerequisites = ["T20188"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the integers by ring completion and compute characteristic by evaluation (`020.is-domain`). Role: leaf. Items: `020.is-domain` (Sage: Domains). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py` and `backends/sage_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U191: T20190
Paths: backends/*_semirings.py, leaves.json, audits/019-semirings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20190 id = "T20190"
    order = 243
    prerequisites = ["T20188"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the integers by ring completion and compute characteristic by evaluation (`019.ring-completion`). Role: leaf. Items: `019.ring-completion` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [019-semirings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/019-semirings.md) names the domain and the method. Answer the requests of each item in `backends/python_semirings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_semirings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/019-semirings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/019-semirings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U192: T20191
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20191 id = "T20191"
    order = 244
    prerequisites = ["T20188"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the integers by ring completion and compute characteristic by evaluation (`022.to-rings`). Role: leaf. Items: `022.to-rings` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U196: T20195
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20195 id = "T20195"
    order = 245
    prerequisites = ["T20188"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the integers by ring completion and compute characteristic by evaluation (`integer-ring.integers`). Role: leaf. Items: `integer-ring.integers` (Sage: IntegerRing_class), `integer-ring.random-integers` (Sage: random_element, random_element). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.420: Factor elements of a commutative monoid modulo units
Deliverable: A caller can run `021.irreducible-and-prime` (2 and 3 are irreducible in ⟨2,3⟩⊂(ℕ,+)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Factor elements of a commutative monoid modulo units”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/021.irreducible-and-prime`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `021.factorization` (6 in ⟨2,3⟩ has the two factorizations 2+2+2, 3+3). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U395: T29055
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29055 id = "T29055"
    order = 246
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29017", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20141", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.420. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.420. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29015 uses T29023; T20174 uses T20246."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29055 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U355: T29015
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29015 id = "T29015"
    order = 247
    prerequisites = ["T29055"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor elements of a commutative monoid modulo units (`021.irreducible-and-prime`). Role: leaf. Items: `021.divisibility` (Sage: divides), `021.irreducible-and-prime` (GAP: IsPrimeInt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_monoids.py`, `backends/sage_commutative_monoids.py` and `backends/gap_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U175: T20174
Paths: backends/*_commutative_monoids.py, leaves.json, audits/021-commutative-monoids.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20174 id = "T20174"
    order = 248
    prerequisites = ["T29055"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor elements of a commutative monoid modulo units (`021.factorization`). Role: leaf. Items: `021.reduced-quotient` (own algorithm), `021.gcd-lcm` (own algorithm), `021.factorization` (GAP numericalsgps: Factorizations). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [021-commutative-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/021-commutative-monoids.md) names the domain and the method. Answer the requests of each item in `backends/python_commutative_monoids.py` and `backends/gap_commutative_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/021-commutative-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/021-commutative-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.76: Identify the prime field and compute square classes in a field
Deliverable: A caller can run `023.prime-fields` (The prime field of F_8 is F2 and of ℚ(√2) is ℚ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Identify the prime field and compute square classes in a field”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/023.prime-fields`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `023.square-classes` (ℚ(√8)=ℚ(√2), class of 8 is that of 2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U194: T20193
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20193 id = "T20193"
    order = 249
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20157", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.76. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.76. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20194 uses T20276, T20277."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20193 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U195: T20194
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20194 id = "T20194"
    order = 250
    prerequisites = ["T20193"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to identify the prime field and compute square classes in a field. Role: leaf. Items: `023.is-field` (Sage: is_field), `023.prime-fields` (Sage: prime_subfield, is_prime_field, RationalField), `023.units-and-inverse` (GAP: Inverse), `023.square-classes` (Sage: is_square, sqrt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/gap_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.425: Evaluate derivations of a commutative ring on polynomial generators
Deliverable: A caller can run `020.derivation` (d/dx on ℤ[x] sends x³ to 3x²) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate derivations of a commutative ring on polynomial generators”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.derivation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U396: T29056
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29056 id = "T29056"
    order = 251
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29023", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.425. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.425. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29021 uses T29030."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29056 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U361: T29021
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29021 id = "T29021"
    order = 252
    prerequisites = ["T29056"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate derivations of a commutative ring on polynomial generators. Role: leaf. Items: `020.derivation` (Sage: RingDerivationModule, RingDerivation). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py` and `backends/sage_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.215: Reduce a polynomial to normal form in a chosen monomial order
Deliverable: A caller can run `009.monomial-order` (lex on ℕ²) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Reduce a polynomial to normal form in a chosen monomial order”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/009.monomial-order`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `groebner-ideals.leading-term` (lt(3xy²+x²) is 3xy² for deglex and x² for lex with x>y), `groebner-ideals.normal-form` (NF(x³)=1 for {x²−y,xy−1,y²−x}, since x³→xy→1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U197: T20196
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20196 id = "T20196"
    order = 253
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20114", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20160", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.215. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.215. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20140 uses T20200; T20197 uses T20282."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20196 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U141: T20140
Paths: backends/*_linear_orders.py, leaves.json, audits/009-linear-orders.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20140 id = "T20140"
    order = 254
    prerequisites = ["T20196"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce a polynomial to normal form in a chosen monomial order (`009.monomial-order`). Role: leaf. Items: `009.monomial-order` (Sage: TermOrder.is_global, matrix, sortkey, Singular orderings), `009.named-monomial-orders` (Sage: TermOrder.sortkey_lex, sortkey_deglex, sortkey_degrevlex, sortkey_block). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [009-linear-orders](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/009-linear-orders.md) names the domain and the method. Answer the requests of each item in `backends/sage_linear_orders.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_linear_orders.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/009-linear-orders.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/009-linear-orders.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U198: T20197
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20197 id = "T20197"
    order = 255
    prerequisites = ["T20196"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce a polynomial to normal form in a chosen monomial order (`groebner-ideals.leading-term`). Role: leaf. Items: `groebner-ideals.matrix-and-block-orders` (Sage: greater_tuple_matrix, greater_tuple_block, sortkey_block, tuple_weight, blocks), `groebner-ideals.leading-term` (Sage: lt, lm, lc), `groebner-ideals.normal-form` (Sage: reduce). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.63: Reduce words in a presented monoid and determine when normal forms decide equality
Deliverable: A caller can run `presented-monoids.word-problem` (aab≡baa in ⟨a,b|ab=ba⟩) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Reduce words in a presented monoid and determine when normal forms decide equality”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/presented-monoids.word-problem`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `presented-monoids.is-confluent` ({ba→ab} on two letters is confluent), `presented-monoids.normal-form` (nf(baab)=aabb for {ba→ab}). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U142: T20141
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20141 id = "T20141"
    order = 256
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20116", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.63. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.63. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20142 uses T20203; T20143 uses T20203, T20204."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20141 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U143: T20142
Paths: backends/*_presented_monoids.py, leaves.json, audits/presented-monoids.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20142 id = "T20142"
    order = 257
    prerequisites = ["T20141"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce words in a presented monoid and determine when normal forms decide equality (`presented-monoids.word-problem`). Role: leaf. Items: `presented-monoids.presentation` (GAP: FactorFreeMonoidByRelations), `presented-monoids.generators` (Sage: monoid_generators), `presented-monoids.lift` (own algorithm), `presented-monoids.word-problem` (GAP: ReducedForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presented-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presented-monoids.md) names the domain and the method. Answer the requests of each item in `backends/gap_presented_monoids.py`, `backends/sage_presented_monoids.py` and `backends/python_presented_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presented_monoids.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presented-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presented-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U144: T20143
Paths: backends/*_presented_monoids.py, leaves.json, audits/presented-monoids.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20143 id = "T20143"
    order = 258
    prerequisites = ["T20141"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to reduce words in a presented monoid and determine when normal forms decide equality (`presented-monoids.is-confluent`). Role: leaf. Items: `presented-monoids.rewriting-system` (Sage: RewritingSystem, rules, reduce), `presented-monoids.is-confluent` (Sage: is_confluent), `presented-monoids.knuth-bendix` (Sage: make_confluent), `presented-monoids.normal-form` (GAP: ReducedForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presented-monoids](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presented-monoids.md) names the domain and the method. Answer the requests of each item in `backends/sage_presented_monoids.py` and `backends/gap_presented_monoids.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presented_monoids.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presented-monoids.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presented-monoids.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.224: Compute affine images and preimages of unions of congruence classes
Deliverable: A caller can run `congruence-sets.normal-form` ({x≡0 or 2 mod 4} has N=2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute affine images and preimages of unions of congruence classes”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/congruence-sets.normal-form`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `congruence-sets.affine-image` (3x+2 sends 1+2ℤ to 5+6ℤ), `congruence-sets.affine-preimage` ({x : 4x≡2 mod 6}=2+3ℤ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U328: T28021
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28021 id = "T28021"
    order = 259
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20161", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.224. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.224. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20198 uses T20283; T20199 uses T20283."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28021 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U199: T20198
Paths: backends/*_congruence_sets.py, leaves.json, audits/congruence-sets.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20198 id = "T20198"
    order = 260
    prerequisites = ["T28021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute affine images and preimages of unions of congruence classes (`congruence-sets.normal-form`). Role: leaf. Items: `congruence-sets.progression` (Sage: IntegerRange IntegerRangeFinite IntegerRangeInfinite IntegerRangeFromMiddle), `congruence-sets.normal-form` (own algorithm), `congruence-sets.boolean-operations` (own algorithm), `congruence-sets.enumerate` (Sage: rank __getitem__ cardinality). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [congruence-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/congruence-sets.md) names the domain and the method. Answer the requests of each item in `backends/sage_congruence_sets.py` and `backends/python_congruence_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_congruence_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/congruence-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/congruence-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U200: T20199
Paths: backends/*_congruence_sets.py, leaves.json, audits/congruence-sets.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20199 id = "T20199"
    order = 261
    prerequisites = ["T28021"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute affine images and preimages of unions of congruence classes (`congruence-sets.affine-image`). Role: leaf. Items: `congruence-sets.affine-image` (own algorithm), `congruence-sets.affine-preimage` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [congruence-sets](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/congruence-sets.md) names the domain and the method. Answer the requests of each item in `backends/python_congruence_sets.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_congruence_sets.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/congruence-sets.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/congruence-sets.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.78: Recover module operations from a ring action on an abelian group
Deliverable: A caller can run `025.from-action` (Z^2 with Z[i] -> End(Z^2) sending i to (a,b)|->(-b,a) is a Z[i]-module and i(i(a,b)) = -(a,b)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover module operations from a ring action on an abelian group”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.from-action`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `025.regular` (U(_Z Z)=Z, and the submodule generated by 4 and 6 is 2Z), `025.scalar-action` (3(1,2)=(3,6), 0x=0 and (-1)x=-x). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U201: T20200
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20200 id = "T20200"
    order = 262
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20163", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.78. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.78. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20201 uses T20286; T20202 uses T20287, T20288."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20200 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U202: T20201
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20201 id = "T20201"
    order = 263
    prerequisites = ["T20200"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover module operations from a ring action on an abelian group (`025.from-action`). Role: leaf. Items: `025.from-action` (GAP: LeftAlgebraModule), `025.from-scalar-operation` (own algorithm), `025.right-modules` (own algorithm), `025.regular` (Hecke: regular_module). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/python_modules_r.py` and `backends/oscar_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U203: T20202
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20202 id = "T20202"
    order = 264
    prerequisites = ["T20200"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover module operations from a ring action on an abelian group (`025.scalar-action`). Role: leaf. Items: `025.zero-module` (CAP: ZeroObject), `025.integer-modules` (Oscar: hom, sub, quo for finitely generated abelian groups), `025.scalar-action` (AbstractAlgebra: *), `025.element-equality` (Sage: FGP_Module elements over Z). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/oscar_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.426: Evaluate and compose linear maps and recover the endomorphism ring
Deliverable: A caller can run `025.hom-module` (Hom_Z(Z/m,Z/n) is isomorphic to Z/gcd(m,n); for the matrix A with rows (1,2), (0,1), (3,-1), A(2,-1)=(0,-1,7), and v after A after u with u(t)=(t,2t) and v(a,b,c)=a-c is t|->4t) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate and compose linear maps and recover the endomorphism ring”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.hom-module`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `025.endomorphism-ring` (End_Z(Z/n)=Z/n and End_Z(Q)=Q). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U397: T29057
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29057 id = "T29057"
    order = 265
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20164", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20166", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.426. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.426. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20203 uses T29032, T20289; T20204 uses T20289; T20206 uses T20292."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29057 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U204: T20203
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20203 id = "T20203"
    order = 266
    prerequisites = ["T29057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate and compose linear maps and recover the endomorphism ring (`025.represented-by-regular`). Role: leaf. Items: `025.represented-by-regular` (own algorithm), `025.linear-map` (Sage: Modules.ParentMethods.module_morphism), `025.identity` (CAP: IdentityMorphism), `025.homothety` (Oscar: multiplication_morphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_r.py`, `backends/sage_modules_r.py`, `backends/gap_modules_r.py` and `backends/oscar_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U205: T20204
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20204 id = "T20204"
    order = 267
    prerequisites = ["T29057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate and compose linear maps and recover the endomorphism ring (`025.hom-module`). Role: leaf. Items: `025.compose` (CAP: PreCompose, PostCompose), `025.hom-group` (QPA: HomOverAlgebra), `025.hom-module` (CAP: InternalHom). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U207: T20206
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20206 id = "T20206"
    order = 268
    prerequisites = ["T29057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate and compose linear maps and recover the endomorphism ring (`025.endomorphism-ring`). Role: leaf. Items: `025.endomorphism-ring` (Sage: Module.endomorphism_ring in sage.modules.module). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_modules_r.py` and `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.79: Identify a module isomorphism by its kernel, cokernel and coimage map
Deliverable: A caller can run `025.product` ((1,1,1,...) is an element of Z^N, and Z^N is uncountable) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Identify a module isomorphism by its kernel, cokernel and coimage map”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.product`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U206: T20205
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20205 id = "T20205"
    order = 269
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29024", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.79. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.79. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29022 uses T29033, T20293."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20205 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U362: T29022
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T29022 id = "T29022"
    order = 270
    prerequisites = ["T20205"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to identify a module isomorphism by its kernel, cokernel and coimage map. Role: leaf. Items: `025.product` (CAP: DirectProduct), `025.equalizer` (CAP: Equalizer), `025.quotient` (Sage: FGP_Module). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_modules_r.py` and `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.427: Recover obstructions to solving a linear equation from an exact sequence
Deliverable: A caller can run `025.snake-lemma` (For multiplication by 2 on 0->Z-2->Z->Z/2->0, d:Z/2->Z/2 is an isomorphism) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover obstructions to solving a linear equation from an exact sequence”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.snake-lemma`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `025.solve-or-refute` ((1,1) is not in the span of (2,0),(0,2) in Z^2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U398: T29058
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29058 id = "T29058"
    order = 271
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29025", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.427. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.427. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20207 uses T20295."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29058 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U208: T20207
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20207 id = "T20207"
    order = 272
    prerequisites = ["T29058"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover obstructions to solving a linear equation from an exact sequence. Role: leaf. Items: `025.snake-lemma` (Macaulay2: connectingMap), `025.solve-or-refute` (Oscar: represents_element, in), `025.choose-solution` (CAP: Lift). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/macaulay2_modules_r.py`, `backends/oscar_modules_r.py`, `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.428: Recover the span and relations of a family using its free module
Deliverable: A caller can run `025.canonical-presentation` (For M=Z/2 the cover R^(U M) is Z^2 and its kernel is free of rank 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the span and relations of a family using its free module”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.canonical-presentation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `028.submodule` ({(a,b): a+b even} in Z^2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U399: T29059
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29059 id = "T29059"
    order = 273
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29026", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20167", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20170", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.428. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.428. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29023 uses T20296; T20208 uses T20296; T20212 uses T20304."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29059 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U363: T29023
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29023 id = "T29023"
    order = 274
    prerequisites = ["T29059"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the span and relations of a family using its free module (`025.free`). Role: leaf. Items: `025.free` (Sage: CombinatorialFreeModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/macaulay2_modules_r.py`, `backends/oscar_modules_r.py`, `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U209: T20208
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20208 id = "T20208"
    order = 275
    prerequisites = ["T29059"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the span and relations of a family using its free module (`025.canonical-presentation`). Role: leaf. Items: `025.free-forgetful-adjunction` (CAP: CoverByFreeModule for a finite generating set), `025.canonical-presentation` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U213: T20212
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20212 id = "T20212"
    order = 276
    prerequisites = ["T29059"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the span and relations of a family using its free module (`028.submodule`). Role: leaf. Items: `028.submodule` (GAP: SubAlgebraModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.80: Form biproducts and recognize a split exact sequence of modules
Deliverable: A caller can run `025.split-sequence` (0->Z->Z^2->Z->0 splits) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Form biproducts and recognize a split exact sequence of modules”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.split-sequence`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U210: T20209
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20209 id = "T20209"
    order = 277
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20169", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.80. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.80. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20210 uses T20299, T20300."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20209 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U211: T20210
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20210 id = "T20210"
    order = 278
    prerequisites = ["T20209"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to form biproducts and recognize a split exact sequence of modules. Role: leaf. Items: `025.direct-sum` (QPA: DirectSumOfQPAModules), `025.split-sequence` (Sage: split), `025.free-to-functions` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/sage_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.431: Compute maps and tensor products from generators and relations
Deliverable: A caller can run `025.balanced-map` ((a,b)|->ab mod 6 from Z/12 x Z to Z/6 is bilinear) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute maps and tensor products from generators and relations”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.balanced-map`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `025.map-from-generators` (There is a map Z/4->Z/2 with 1|->1, and Z/6->Z/6 with 1|->2, which is not invertible), `025.tensor-hom-adjunction` (Hom_Z(Z/m tensor Z/n,W)=elements of W killed by m and by n). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U214: T20213
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20213 id = "T20213"
    order = 279
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29027", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20172", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.431. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.431. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29024 uses T20301; T20214 uses T20307, T20308; T20215 uses T20308."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20213 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U364: T29024
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29024 id = "T29024"
    order = 280
    prerequisites = ["T20213"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute maps and tensor products from generators and relations (`025.balanced-map`). Role: leaf. Items: `025.balanced-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/sage_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U215: T20214
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20214 id = "T20214"
    order = 281
    prerequisites = ["T20213"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute maps and tensor products from generators and relations (`025.map-from-generators`). Role: leaf. Items: `025.from-generators-relations` (Sage: FGP_Module over Z), `025.map-from-generators` (Sage: FGP_Module elements over Z), `025.map-equality` (CAP: IsCongruentForMorphisms), `025.tensor` (CAP: TensorProductOnObjects). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_modules_r.py` and `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U216: T20215
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20215 id = "T20215"
    order = 282
    prerequisites = ["T20213"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute maps and tensor products from generators and relations (`025.tensor-hom-adjunction`). Role: leaf. Items: `025.tensor-hom-adjunction` (CAP: TensorProductToInternalHomLeftAdjunctMorphism, EvaluationMorphism), `025.tensor-monoidal` (CAP: AssociatorLeftToRight, LeftUnitor, Braiding). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.429: Compare restriction, extension and coextension of scalars by their pairings
Deliverable: A caller can run `025.restriction-of-scalars` (C restricted to the reals has dimension 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare restriction, extension and coextension of scalars by their pairings”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.restriction-of-scalars`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U400: T29060
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29060 id = "T29060"
    order = 283
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29028", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T29030", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.429. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.429. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20211 uses T29034; T29026 uses T29035."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29060 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U212: T20211
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20211 id = "T20211"
    order = 284
    prerequisites = ["T29060"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare restriction, extension and coextension of scalars by their pairings (`025.restriction-of-scalars`). Role: leaf. Items: `025.restriction-of-scalars` (GAP: ModuleByRestriction). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U366: T29026
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29026 id = "T29026"
    order = 285
    prerequisites = ["T29060"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare restriction, extension and coextension of scalars by their pairings (`025.double-dual`). Role: leaf. Items: `025.double-dual` (QPA: FromIdentityToDoubleStarHomomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.82: Compute an ideal quotient ring and recover its ideals by correspondence
Deliverable: A caller can run `047.ideal` (The ideals of ℤ/12 form the divisor lattice of 12 with 6 elements) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute an ideal quotient ring and recover its ideals by correspondence”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/047.ideal`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U217: T20216
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20216 id = "T20216"
    order = 286
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20174", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.82. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.82. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20217 uses T20313, T20314; T20218 uses T20314, T20315."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20216 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U218: T20217
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20217 id = "T20217"
    order = 287
    prerequisites = ["T20216"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute an ideal quotient ring and recover its ideals by correspondence (`047.ideal`). Role: leaf. Items: `047.ideal` (Sage: Ideal_generic, ideal), `047.membership` (Sage: reduce), `047.sum` (Oscar: +), `047.extension-contraction` (Sage: pushforward, inverse_image, apply_morphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_ideals_r.py` and `backends/oscar_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U219: T20218
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20218 id = "T20218"
    order = 288
    prerequisites = ["T20216"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute an ideal quotient ring and recover its ideals by correspondence (`047.annihilator`). Role: leaf. Items: `047.annihilator` (Singular: quotient), `047.is-finitely-generated` (Sage: gens). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/singular_ideals_r.py` and `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.430: Compute annihilators, the torsion quotient and its splitting
Deliverable: A caller can run `025.torsion` (tors(Z+Z/4)=Z/4 and tors(R*)={-1,1} for the multiplicative group of the reals) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute annihilators, the torsion quotient and its splitting”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.torsion`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U401: T29061
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29061 id = "T29061"
    order = 289
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29029", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.430. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.430. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29025 uses T20302."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29061 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U365: T29025
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T29025 id = "T29025"
    order = 290
    prerequisites = ["T29061"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute annihilators, the torsion quotient and its splitting. Role: leaf. Items: `025.torsion` (Sage: invariants of FGP modules over Z), `025.is-projective` (QPA: IsProjectiveModule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py` and `backends/sage_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.432: Adjoin a root, compare the resulting presentations and test integrality
Deliverable: A caller can run `022.square-root` (4 has in ℤ/15 the roots 2,7,8,13) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Adjoin a root, compare the resulting presentations and test integrality”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/022.square-root`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `047.is-principal` ((4,6)⊂ℤ is principal). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U222: T20221
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20221 id = "T20221"
    order = 291
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20175", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20177", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.432. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.432. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20219 uses T20317; T20220 uses T20318; T20222 uses T29040."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20221 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U220: T20219
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20219 id = "T20219"
    order = 292
    prerequisites = ["T20221"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to adjoin a root, compare the resulting presentations and test integrality (`022.square-root`). Role: leaf. Items: `022.divides` (Sage: divides), `022.square-root` (Sage: is_square, sqrt, nth_root), `022.roots-of-unity` (Sage: zeta, zeta_order). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U221: T20220
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20220 id = "T20220"
    order = 293
    prerequisites = ["T20221"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to adjoin a root, compare the resulting presentations and test integrality (`022.integral-element`). Role: leaf. Items: `022.integral-element` (Sage: is_integral). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U223: T20222
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20222 id = "T20222"
    order = 294
    prerequisites = ["T20221"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to adjoin a root, compare the resulting presentations and test integrality (`047.is-principal`). Role: leaf. Items: `047.is-principal` (Sage: is_principal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.434: Recover the space of lifts in a linear square from the kernel and cokernel
Deliverable: A caller can run `027.square` ((2,1) is a square from 2:Z->Z to 1:Z->Z) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the space of lifts in a linear square from the kernel and cokernel”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/027.square`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U402: T29062
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29062 id = "T29062"
    order = 295
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20179", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.434. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.434. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20224 uses T20326."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29062 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U225: T20224
Paths: backends/*_arrows_modules_r.py, leaves.json, audits/027-arrows-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20224 id = "T20224"
    order = 296
    prerequisites = ["T29062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the space of lifts in a linear square from the kernel and cokernel. Role: leaf. Items: `027.square` (CAP: IsCongruentForMorphisms on the two composites), `027.domain` (CAP: Source), `027.codomain` (CAP: Range). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [027-arrows-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/027-arrows-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_arrows_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/027-arrows-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/027-arrows-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.84: Determine a map by generators and compare the relations of two covers
Deliverable: A caller can run `051.schanuel` (covers ℤ → ℤ/2 and (1̄,1̄) : ℤ² → ℤ/2 give kernels of rank 1 and 2 with 1+2 = 2+1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine a map by generators and compare the relations of two covers”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/051.schanuel`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U226: T20225
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20225 id = "T20225"
    order = 297
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20181", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.84. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.84. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20226 uses T20331; T20227 uses T20333."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20225 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U227: T20226
Paths: backends/*_free_cover_indexed.py, leaves.json, audits/051-free-cover-indexed.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20226 id = "T20226"
    order = 298
    prerequisites = ["T20225"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine a map by generators and compare the relations of two covers (`051.from-generators`). Role: leaf. Items: `051.from-generators` (Sage: cover), `051.generators` (Sage: gens), `051.forget-to-modules` (own algorithm), `051.fibre-is-poset` (Sage: is_submodule). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [051-free-cover-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/051-free-cover-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_free_cover_indexed.py` and `backends/python_free_cover_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/051-free-cover-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/051-free-cover-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U228: T20227
Paths: backends/*_free_cover_indexed.py, leaves.json, audits/051-free-cover-indexed.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20227 id = "T20227"
    order = 299
    prerequisites = ["T20225"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine a map by generators and compare the relations of two covers (`051.schanuel`). Role: leaf. Items: `051.compatible-lifts` (Sage: lift), `051.schanuel` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [051-free-cover-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/051-free-cover-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_free_cover_indexed.py` and `backends/python_free_cover_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/051-free-cover-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/051-free-cover-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.433: Construct a localization and recover the fraction field with its integer embedding
Deliverable: A caller can run `022.localization` (ℤ[1/6]→ℤ/5 exists with 1/6↦1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a localization and recover the fraction field with its integer embedding”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/022.localization`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `023.integers-in-fractions` (6/3↦2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U403: T29063
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29063 id = "T29063"
    order = 300
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29031", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20183", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.433. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.433. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29027 uses T29038; T20229 uses T20336."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29063 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U367: T29027
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29027 id = "T29027"
    order = 301
    prerequisites = ["T29063"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a localization and recover the fraction field with its integer embedding (`022.localization`). Role: leaf. Items: `022.localization` (Sage: Localization, localization). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U230: T20229
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20229 id = "T20229"
    order = 302
    prerequisites = ["T29063"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a localization and recover the fraction field with its integer embedding (`023.integers-in-fractions`). Role: leaf. Items: `023.integers-in-fractions` (Sage: FractionFieldEmbeddingSection), `023.finite-presentation` (Singular: ring). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/singular_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.226: Compute endomorphisms and direct sums of abelian groups as modules
Deliverable: A caller can run `020.endomorphism-ring` (End(ℤ)=ℤ and End((ℤ/2)²)=M_2(F2) has 16 elements) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute endomorphisms and direct sums of abelian groups as modules”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/020.endomorphism-ring`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `088.to-modules` (tensor, Hom, exactness of 025 apply). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U231: T20230
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20230 id = "T20230"
    order = 303
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20182", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20185", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.226. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.226. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20228 uses T20335; T20231 uses T20339."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20230 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U229: T20228
Paths: backends/*_rings.py, leaves.json, audits/020-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20228 id = "T20228"
    order = 304
    prerequisites = ["T20230"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute endomorphisms and direct sums of abelian groups as modules (`020.endomorphism-ring`). Role: leaf. Items: `020.endomorphism-ring` (GAP: AutomorphismGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [020-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/020-rings.md) names the domain and the method. Answer the requests of each item in `backends/gap_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/020-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/020-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U232: T20231
Paths: backends/*_abelian_groups.py, leaves.json, audits/088-abelian-groups.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20231 id = "T20231"
    order = 305
    prerequisites = ["T20230"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute endomorphisms and direct sums of abelian groups as modules (`088.to-modules`). Role: leaf. Items: `088.to-modules` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [088-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/088-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/python_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_abelian_groups.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/088-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/088-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.225: Compute a semilinear map and recover the scalar restriction by a cartesian lift
Deliverable: A caller can run `026.semilinear-map` (Conjugation C->C is semilinear over conjugation) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute a semilinear map and recover the scalar restriction by a cartesian lift”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/026.semilinear-map`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U329: T28022
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28022 id = "T28022"
    order = 306
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20178", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.225. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.225. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20223 uses T20323."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28022 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U224: T20223
Paths: backends/*_modules_total.py, leaves.json, audits/026-modules-total.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20223 id = "T20223"
    order = 307
    prerequisites = ["T28022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a semilinear map and recover the scalar restriction by a cartesian lift. Role: leaf. Items: `026.semilinear-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [026-modules-total](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/026-modules-total.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_total.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_total.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/026-modules-total.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/026-modules-total.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.228: Recover an ideal and its initial ideal from a reduced Gröbner basis
Deliverable: A caller can run `groebner-ideals.groebner-basis` (For (x²−y,xy−1), deglex x>y: {x²−y,xy−1,y²−x}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover an ideal and its initial ideal from a reduced Gröbner basis”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/groebner-ideals.groebner-basis`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `generated-ideals.from-family` ((2,0,4) in ℤ has 3 generators and ideal 2ℤ). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U332: T28025
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28025 id = "T28025"
    order = 308
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20186", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20187", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.228. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.228. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20232 uses T20340; T20233 uses T20341."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28025 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U233: T20232
Paths: backends/*_generated_ideals.py, leaves.json, audits/generated-ideals.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20232 id = "T20232"
    order = 309
    prerequisites = ["T28025"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover an ideal and its initial ideal from a reduced Gröbner basis (`generated-ideals.from-family`). Role: leaf. Items: `generated-ideals.from-family` (Sage: ideal), `generated-ideals.forget-generators` (own algorithm), `generated-ideals.principal-generator` (Sage: gens_reduced, gen). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [generated-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/generated-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_generated_ideals.py` and `backends/python_generated_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_generated_ideals.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/generated-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/generated-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U234: T20233
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20233 id = "T20233"
    order = 310
    prerequisites = ["T28025"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover an ideal and its initial ideal from a reduced Gröbner basis (`groebner-ideals.groebner-basis`). Role: leaf. Items: `groebner-ideals.initial-ideal` (Singular: lead), `groebner-ideals.groebner-basis` (Sage: groebner_basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/singular_groebner_ideals.py` and `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.86: Test independence of an indexed family, extend it and recover a basis of its span
Deliverable: A caller can run `053.extend-to-basis` (over ℚ, (2,0) extends to a basis with a standard vector) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Test independence of an indexed family, extend it and recover a basis of its span”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/053.extend-to-basis`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U235: T20234
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20234 id = "T20234"
    order = 311
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20189", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.86. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.86. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20235 uses T20344, T20347."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20234 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U236: T20235
Paths: backends/*_based_module_indexed.py, leaves.json, audits/053-based-module-indexed.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20235 id = "T20235"
    order = 312
    prerequisites = ["T20234"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to test independence of an indexed family, extend it and recover a basis of its span. Role: leaf. Items: `053.to-free-cover` (own algorithm), `053.extend-to-basis` (Sage: complement). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [053-based-module-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/053-based-module-indexed.md) names the domain and the method. Answer the requests of each item in `backends/python_based_module_indexed.py` and `backends/sage_based_module_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_module_indexed.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/053-based-module-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/053-based-module-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.436: Convert an ordered basis to coordinates and compute dual and tensor bases
Deliverable: A caller can run `054.basis-torsor` (ℤ has the two bases (1),(−1), a torsor under {±1}) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Convert an ordered basis to coordinates and compute dual and tensor bases”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/054.basis-torsor`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U404: T29064
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29064 id = "T29064"
    order = 313
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20190", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.436. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.436. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20236 uses T20349."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29064 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U237: T20236
Paths: backends/*_based_module.py, leaves.json, audits/054-based-module.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20236 id = "T20236"
    order = 314
    prerequisites = ["T29064"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to convert an ordered basis to coordinates and compute dual and tensor bases. Role: leaf. Items: `054.basis-torsor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [054-based-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/054-based-module.md) names the domain and the method. Answer the requests of each item in `backends/python_based_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/054-based-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/054-based-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.87: Change the basis of a linear map and read off a quotient basis from echelon data
Deliverable: A caller can run `055.echelon-family` (span of b_1+b_2, b_1−b_2 over ℚ has the reduced family b_1, b_2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Change the basis of a linear map and read off a quotient basis from echelon data”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/055.echelon-family`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U238: T20237
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20237 id = "T20237"
    order = 315
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20192", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.87. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.87. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20238 uses T20353."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20237 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U239: T20238
Paths: backends/*_coord_indexed.py, leaves.json, audits/055-coord-indexed.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20238 id = "T20238"
    order = 316
    prerequisites = ["T20237"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to change the basis of a linear map and read off a quotient basis from echelon data. Role: leaf. Items: `055.triangular-map` (Sage: TriangularModuleMorphism), `055.echelon-family` (Sage: echelon_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [055-coord-indexed](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/055-coord-indexed.md) names the domain and the method. Answer the requests of each item in `backends/sage_coord_indexed.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_coord_indexed.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/055-coord-indexed.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/055-coord-indexed.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.437: Evaluate compositions, direct sums and tensor products of maps using matrices
Deliverable: A caller can run `matrices-r.composition` ([[1,1],[0,1]]² = [[1,2],[0,1]]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate compositions, direct sums and tensor products of maps using matrices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/matrices-r.composition`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U405: T29065
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29065 id = "T29065"
    order = 317
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20193", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.437. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.437. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20239 uses T20354, T20355; T20240 uses T20355."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29065 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U240: T20239
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20239 id = "T20239"
    order = 318
    prerequisites = ["T29065"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate compositions, direct sums and tensor products of maps using matrices (`matrices-r.composition`). Role: leaf. Items: `matrices-r.matrix` (Sage: matrix), `matrices-r.composition` (AbstractAlgebra: mul!), `matrices-r.to-modules` (Sage: linear_transformation), `matrices-r.biproduct` (Sage: block_matrix). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py` and `backends/oscar_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U241: T20240
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20240 id = "T20240"
    order = 319
    prerequisites = ["T29065"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate compositions, direct sums and tensor products of maps using matrices (`matrices-r.transpose`). Role: leaf. Items: `matrices-r.transpose` (Sage: transpose). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.438: Compute the determinant, adjugate and characteristic polynomial of a structured matrix
Deliverable: A caller can run `matrices-r.determinant` (det [[1,2],[3,4]] = −2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the determinant, adjugate and characteristic polynomial of a structured matrix”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/matrices-r.determinant`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U406: T29066
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29066 id = "T29066"
    order = 320
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29032", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.438. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.438. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29028 uses T20357."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29066 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U368: T29028
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29028 id = "T29028"
    order = 321
    prerequisites = ["T29066"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the determinant, adjugate and characteristic polynomial of a structured matrix. Role: leaf. Items: `matrices-r.determinant` (Sage: det). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.88: Solve integral systems and congruences by normal forms and complete primitive rows
Deliverable: A caller can run `matrices-r.smith-form` (diag(2,3) has D = diag(1,6) with U = [[−1,1],[−3,2]], V = [[1,−3],[1,−2]]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Solve integral systems and congruences by normal forms and complete primitive rows”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/matrices-r.smith-form`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U242: T20241
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20241 id = "T20241"
    order = 322
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20195", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.88. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.88. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20242 uses T20361."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20241 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U243: T20242
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20242 id = "T20242"
    order = 323
    prerequisites = ["T20241"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to solve integral systems and congruences by normal forms and complete primitive rows. Role: leaf. Items: `matrices-r.row-echelon` (Sage: echelon_form), `matrices-r.hermite-form` (Sage: hermite_form), `matrices-r.smith-form` (Sage: smith_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.229: Decide isomorphism of free modules after forgetting the chosen bases
Deliverable: A caller can run `057.free` (ℤ² and ℤ[x] are free over ℤ) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Decide isomorphism of free modules after forgetting the chosen bases”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/057.free`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U333: T28026
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28026 id = "T28026"
    order = 324
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20196", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.229. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.229. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20243 uses T20363, T20364."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28026 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U244: T20243
Paths: backends/*_free_modules.py, leaves.json, audits/057-free-modules.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20243 id = "T20243"
    order = 325
    prerequisites = ["T28026"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to decide isomorphism of free modules after forgetting the chosen bases. Role: leaf. Items: `057.free` (Hecke: is_free), `057.submodules-over-pid` (PARI/GP 2.15.4: mathnf (built-in help ?mathnf)), `057.projective-torsion-free` (Macaulay2: isFreeModule), `057.choose-basis` (Hecke: basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [057-free-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/057-free-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_free_modules.py`, `backends/pari_free_modules.py` and `backends/macaulay2_free_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/057-free-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/057-free-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.89: Recover a minimal generating family from a finite cover
Deliverable: A caller can run `058.minimal-number-of-generators` (μ(ℤ/2⊕ℤ/3) = 1 and μ(ℤ/2⊕ℤ/2) = 2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a minimal generating family from a finite cover”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/058.minimal-number-of-generators`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `052.minimal-cover` (over ℤ_(2) the module ℤ/2⊕ℤ/4 needs exactly 2 generators). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U245: T20244
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20244 id = "T20244"
    order = 326
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20198", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20200", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.89. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.89. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20245 uses T20369; T20248 uses T20374."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20244 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U246: T20245
Paths: backends/*_finitely_generated_modules.py, leaves.json, audits/058-finitely-generated-modules.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20245 id = "T20245"
    order = 327
    prerequisites = ["T20244"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a minimal generating family from a finite cover (`058.minimal-number-of-generators`). Role: leaf. Items: `058.choose-cover` (Sage: gens), `058.noetherian` (Sage: intersection), `058.minimal-number-of-generators` (GAP: RankPGroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [058-finitely-generated-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/058-finitely-generated-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finitely_generated_modules.py` and `backends/gap_finitely_generated_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_generated_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/058-finitely-generated-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/058-finitely-generated-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U249: T20248
Paths: backends/*_free_cover.py, leaves.json, audits/052-free-cover.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20248 id = "T20248"
    order = 328
    prerequisites = ["T20244"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a minimal generating family from a finite cover (`052.minimal-cover`). Role: leaf. Items: `052.minimal-cover` (Singular 4.3.2: prune (kernel command)). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [052-free-cover](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/052-free-cover.md) names the domain and the method. Answer the requests of each item in `backends/singular_free_cover.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_free_cover.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/052-free-cover.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/052-free-cover.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.440: Recover a cyclic module from an ideal and decompose it by coprime factors
Deliverable: A caller can run `085.chinese-remainder` (ℤ/2⊕ℤ/3 ≅ ℤ/6 with 1̄ ↦ (1̄,1̄)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover a cyclic module from an ideal and decompose it by coprime factors”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/085.chinese-remainder`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U407: T29067
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29067 id = "T29067"
    order = 329
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20199", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.440. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.440. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20247 uses T20372, T20373."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29067 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U248: T20247
Paths: backends/*_cyclic_modules.py, leaves.json, audits/085-cyclic-modules.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20247 id = "T20247"
    order = 330
    prerequisites = ["T29067"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover a cyclic module from an ideal and decompose it by coprime factors. Role: leaf. Items: `085.cyclic` (GAP: IsCyclic), `085.chinese-remainder` (GAP: ChineseRem). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [085-cyclic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/085-cyclic-modules.md) names the domain and the method. Answer the requests of each item in `backends/gap_cyclic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_cyclic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/085-cyclic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/085-cyclic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.439: Classify finitely generated modules by invariant factors and primary summands
Deliverable: A caller can run `058.structure-theorem` (ℤ/4⊕ℤ/6 ≅ ℤ/2⊕ℤ/12) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify finitely generated modules by invariant factors and primary summands”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/058.structure-theorem`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U408: T29068
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29068 id = "T29068"
    order = 331
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29033", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.439. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.439. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29029 uses T29044; T20246 uses T29044."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29068 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U369: T29029
Paths: backends/*_finitely_generated_modules.py, leaves.json, audits/058-finitely-generated-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29029 id = "T29029"
    order = 332
    prerequisites = ["T29068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finitely generated modules by invariant factors and primary summands (`058.structure-theorem`). Role: leaf. Items: `058.structure-theorem` (Sage: invariants). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [058-finitely-generated-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/058-finitely-generated-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finitely_generated_modules.py` and `backends/gap_finitely_generated_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_generated_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/058-finitely-generated-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/058-finitely-generated-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U247: T20246
Paths: backends/*_finitely_generated_modules.py, leaves.json, audits/058-finitely-generated-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20246 id = "T20246"
    order = 333
    prerequisites = ["T29068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finitely generated modules by invariant factors and primary summands (`058.divisors-conversion`). Role: leaf. Items: `058.divisors-conversion` (GAP: AbelianInvariantsOfList). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [058-finitely-generated-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/058-finitely-generated-modules.md) names the domain and the method. Answer the requests of each item in `backends/gap_finitely_generated_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_generated_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/058-finitely-generated-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/058-finitely-generated-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.90: Classify finite free modules by rank and compare the choices of basis
Deliverable: A caller can run `059.finite-free` (Hom_ℤ(ℤ²,ℤ) is finite free) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify finite free modules by rank and compare the choices of basis”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/059.finite-free`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U250: T20249
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20249 id = "T20249"
    order = 334
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20202", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.90. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.90. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20250 uses T20378."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20249 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U251: T20250
Paths: backends/*_finite_rank_modules.py, leaves.json, audits/059-finite-rank-modules.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20250 id = "T20250"
    order = 335
    prerequisites = ["T20249"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finite free modules by rank and compare the choices of basis. Role: leaf. Items: `059.finite-free` (Hecke: is_free). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [059-finite-rank-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/059-finite-rank-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finite_rank_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_rank_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/059-finite-rank-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/059-finite-rank-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.91: Recover finitely generated abelian groups, subgroups and maps in decomposition coordinates
Deliverable: A caller can run `fg-abelian-groups.isomorphism-decision` (ℤ/2⊕ℤ/6≅ℤ/2⊕ℤ/2⊕ℤ/3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover finitely generated abelian groups, subgroups and maps in decomposition coordinates”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/fg-abelian-groups.isomorphism-decision`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `decomposed-abelian-groups.matrix-of-homomorphism` (ℤ/2→ℤ/4 is (2)), `decomposed-abelian-groups.subgroup-as-lattice` (in ℤ/4 L=2ℤ gives 2ℤ/4). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U252: T20251
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20251 id = "T20251"
    order = 336
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20204", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20205", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.91. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.91. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20252 uses T20390; T20253 uses T20391; T20254 uses T20391, T20392."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20251 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U253: T20252
Paths: backends/*_fg_abelian_groups.py, leaves.json, audits/fg-abelian-groups.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20252 id = "T20252"
    order = 337
    prerequisites = ["T20251"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover finitely generated abelian groups, subgroups and maps in decomposition coordinates (`fg-abelian-groups.isomorphism-decision`). Role: leaf. Items: `fg-abelian-groups.structure` (Sage: AdditiveAbelianGroup), `fg-abelian-groups.invariants` (Sage: invariants, elementary_divisors), `fg-abelian-groups.isomorphism-decision` (Sage: is_isomorphic). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [fg-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/fg-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_fg_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fg_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/fg-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/fg-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U254: T20253
Paths: backends/*_decomposed_abelian_groups.py, leaves.json, audits/decomposed-abelian-groups.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20253 id = "T20253"
    order = 338
    prerequisites = ["T20251"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover finitely generated abelian groups, subgroups and maps in decomposition coordinates (`decomposed-abelian-groups.matrix-of-homomorphism`). Role: leaf. Items: `decomposed-abelian-groups.decomposition` (Sage: AbelianGroup), `decomposed-abelian-groups.exponent-vector` (Sage: exponents), `decomposed-abelian-groups.values-map` (Sage: AbelianGroupWithValues), `decomposed-abelian-groups.matrix-of-homomorphism` (Sage: kernel, image). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [decomposed-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/decomposed-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_decomposed_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_decomposed_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/decomposed-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/decomposed-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U255: T20254
Paths: backends/*_decomposed_abelian_groups.py, leaves.json, audits/decomposed-abelian-groups.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20254 id = "T20254"
    order = 339
    prerequisites = ["T20251"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover finitely generated abelian groups, subgroups and maps in decomposition coordinates (`decomposed-abelian-groups.subgroup-as-lattice`). Role: leaf. Items: `decomposed-abelian-groups.canonical-decompositions` (Sage: basis_from_generators), `decomposed-abelian-groups.subgroup-as-lattice` (Sage: AbelianGroup_subgroup). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [decomposed-abelian-groups](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/decomposed-abelian-groups.md) names the domain and the method. Answer the requests of each item in `backends/sage_decomposed_abelian_groups.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_decomposed_abelian_groups.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/decomposed-abelian-groups.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/decomposed-abelian-groups.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.230: Compute extension degrees and distinguish embeddings by their square root branches
Deliverable: A caller can run `023.extension-degree` ([ℚ(√2,√3):ℚ]=4) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute extension degrees and distinguish embeddings by their square root branches”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/023.extension-degree`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `023.embeddings` (Hom(ℚ(2^{1/3}),ℂ) has 3 elements and Hom(ℚ(2^{1/3}),ℝ) has 1), `023.square-root-branches` (√4=2; √−1·√−1=−1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U334: T28027
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28027 id = "T28027"
    order = 340
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20206", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.230. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.230. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20255 uses T20393; T20256 uses T20393."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28027 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U256: T20255
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20255 id = "T20255"
    order = 341
    prerequisites = ["T28027"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute extension degrees and distinguish embeddings by their square root branches (`023.extension-degree`). Role: leaf. Items: `023.extension-degree` (Sage: degree_over, relative_degree, is_finite_over, absolute_degree), `023.algebraic-element` (Sage: minpoly), `023.embeddings` (Sage: embeddings), `023.real-and-complex-fields` (Sage: AA, RealIntervalField). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U257: T20256
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20256 id = "T20256"
    order = 342
    prerequisites = ["T28027"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute extension degrees and distinguish embeddings by their square root branches (`023.square-root-branches`). Role: leaf. Items: `023.square-root-branches` (Sage: sqrt). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.92: Recover polynomial coefficients and divide by a monic polynomial
Deliverable: A caller can run `polynomial-rings.coefficients` (3x²y−5: over ℤ support {(2,1),(0,0)}, 2 terms, constant coefficient −5) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover polynomial coefficients and divide by a monic polynomial”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/polynomial-rings.coefficients`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `polynomial-rings.division-by-monic` (x³=(x)(x²+1)+(−x); pseudo: 2²x²=(2x−1)(2x+1)+1). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U259: T20258
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20258 id = "T20258"
    order = 343
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20209", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.92. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.92. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20259 uses T20398."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20258 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U260: T20259
Paths: backends/*_polynomial_rings.py, leaves.json, audits/polynomial-rings.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20259 id = "T20259"
    order = 344
    prerequisites = ["T20258"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover polynomial coefficients and divide by a monic polynomial. Role: leaf. Items: `polynomial-rings.coefficients` (Sage: coefficients, monomials, exponents, constant_coefficient, monomial_coefficient …), `polynomial-rings.degree` (Sage: degree, weighted_degree), `polynomial-rings.leading-coefficient` (Sage: leading_coefficient, is_monic, monic, leading_support, trailing_support), `polynomial-rings.division-by-monic` (Sage: quo_rem, pseudo_quo_rem). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [polynomial-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/polynomial-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_polynomial_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_polynomial_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/polynomial-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/polynomial-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.93: Compare module invariants, construct isomorphisms and recover automorphisms as units
Deliverable: A caller can run `030.isomorphism-decision` (Z/6=Z/2+Z/3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compare module invariants, construct isomorphisms and recover automorphisms as units”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/030.isomorphism-decision`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U261: T20260
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20260 id = "T20260"
    order = 345
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20211", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.93. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.93. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20261 uses T20401, T20402; T20262 uses T20402, T20403."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20260 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U262: T20261
Paths: backends/*_core_modules_r.py, leaves.json, audits/030-core-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20261 id = "T20261"
    order = 346
    prerequisites = ["T20260"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare module invariants, construct isomorphisms and recover automorphisms as units (`030.isomorphism-decision`). Role: leaf. Items: `030.isomorphism` (QPA: IsomorphismOfModules), `030.isomorphism-decision` (GAP: MTX.Isomorphism, MTX.IsEquivalent), `030.choose-isomorphism` (QPA: IsomorphismOfModules), `030.action-by-functors` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [030-core-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/030-core-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_core_modules_r.py` and `backends/python_core_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/030-core-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/030-core-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U263: T20262
Paths: backends/*_core_modules_r.py, leaves.json, audits/030-core-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20262 id = "T20262"
    order = 347
    prerequisites = ["T20260"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compare module invariants, construct isomorphisms and recover automorphisms as units (`030.rank`). Role: leaf. Items: `030.rank` (Oscar: rank), `030.number-of-generators` (Sage: ngens after Smith form over Z), `030.fitting-ideal` (Singular: fitting). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [030-core-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/030-core-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_core_modules_r.py`, `backends/sage_core_modules_r.py` and `backends/singular_core_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/030-core-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/030-core-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.94: Compute sums and intersections of submodules and project along a complement
Deliverable: A caller can run `028.membership` ((2,4) in Z(1,2)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute sums and intersections of submodules and project along a complement”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/028.membership`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U264: T20263
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20263 id = "T20263"
    order = 348
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20213", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.94. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.94. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20264 uses T20406, T20407."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20263 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U265: T20264
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20264 id = "T20264"
    order = 349
    prerequisites = ["T20263"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute sums and intersections of submodules and project along a complement. Role: leaf. Items: `028.membership` (Oscar: in, represents_element), `028.order` (CAP: IsDominating), `028.bottom-top` (own algorithm), `028.lattice` (GAP: MTX.BasesSubmodules). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_modules_r.py`, `backends/gap_subobjects_modules_r.py` and `backends/python_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.95: Compute ideal radicals and saturations and test the Chinese remainder decomposition
Deliverable: A caller can run `047.radical` (√(12)=(6) in ℤ, √(x²,xy)=(x)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute ideal radicals and saturations and test the Chinese remainder decomposition”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/047.radical`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `028.product-with-ideal` (2(Z/8)=2Z/8). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U266: T20265
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20265 id = "T20265"
    order = 350
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20215", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20216", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.95. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.95. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20266 uses T20413, T20414; T20267 uses T20415."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20265 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U267: T20266
Paths: backends/*_ideals_r.py, leaves.json, audits/047-ideals-r.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20266 id = "T20266"
    order = 351
    prerequisites = ["T20265"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute ideal radicals and saturations and test the Chinese remainder decomposition (`047.radical`). Role: leaf. Items: `047.product` (Singular: mult), `047.radical` (Sage: radical, radical), `047.is-prime` (Sage: is_prime), `047.is-maximal` (Sage: is_maximal). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [047-ideals-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/047-ideals-r.md) names the domain and the method. Answer the requests of each item in `backends/singular_ideals_r.py` and `backends/sage_ideals_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_ideals_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/047-ideals-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/047-ideals-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U268: T20267
Paths: backends/*_subobjects_modules_r.py, leaves.json, audits/028-subobjects-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20267 id = "T20267"
    order = 352
    prerequisites = ["T20265"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute ideal radicals and saturations and test the Chinese remainder decomposition (`028.product-with-ideal`). Role: leaf. Items: `028.product-with-ideal` (Oscar: *). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [028-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/028-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/028-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/028-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.444: Descend a linear map to a quotient and compare successive quotients
Deliverable: A caller can run `048.quotient` (Z->Z/6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Descend a linear map to a quotient and compare successive quotients”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/048.quotient`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U409: T29069
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29069 id = "T29069"
    order = 353
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20217", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.444. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.444. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20268 uses T20416."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29069 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U269: T20268
Paths: backends/*_quotients_modules_r.py, leaves.json, audits/048-quotients-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20268 id = "T20268"
    order = 354
    prerequisites = ["T29069"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to descend a linear map to a quotient and compare successive quotients. Role: leaf. Items: `048.quotient` (CAP: IsEpimorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [048-quotients-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/048-quotients-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_quotients_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quotients_modules_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/048-quotients-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/048-quotients-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.96: Recover quotient invariants and composition lengths under transport of submodules
Deliverable: A caller can run `025.composition-series` (Z/12 has factors Z/2,Z/2,Z/3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover quotient invariants and composition lengths under transport of submodules”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.composition-series`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `029.isomorphism` (The swap carries Z x 0 to 0 x Z in Z^2). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U270: T20269
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20269 id = "T20269"
    order = 355
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20219", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20220", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.96. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.96. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20270 uses T20422; T20271 uses T20425."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20269 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U271: T20270
Paths: backends/*_core_subobjects_modules_r.py, leaves.json, audits/029-core-subobjects-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20270 id = "T20270"
    order = 356
    prerequisites = ["T20269"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover quotient invariants and composition lengths under transport of submodules (`029.isomorphism`). Role: leaf. Items: `029.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [029-core-subobjects-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/029-core-subobjects-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/python_core_subobjects_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_core_subobjects_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/029-core-subobjects-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/029-core-subobjects-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U272: T20271
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20271 id = "T20271"
    order = 357
    prerequisites = ["T20269"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover quotient invariants and composition lengths under transport of submodules (`025.composition-series`). Role: leaf. Items: `025.simple` (GAP: MTX.IsIrreducible), `025.composition-series` (GAP: MTX.BasesCompositionSeries, MTX.CompositionFactors), `025.length` (Oscar: length). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/oscar_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.445: Transport maps between finite presentations and recover subquotients
Deliverable: A caller can run `025.coherent` (k[x_1,x_2,…] is coherent and not noetherian) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Transport maps between finite presentations and recover subquotients”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/025.coherent`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `finitely-presented-modules-r.with-presentation` (Z/2 as coker(2), and as coker(2,0;0,1)). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U410: T29070
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29070 id = "T29070"
    order = 358
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29034", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20221", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.445. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.445. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29030 uses T29048; T20272 uses T20427, T20428."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29070 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U370: T29030
Paths: backends/*_modules_r.py, leaves.json, audits/025-modules-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29030 id = "T29030"
    order = 359
    prerequisites = ["T29070"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport maps between finite presentations and recover subquotients (`025.coherent`). Role: leaf. Items: `025.coherent` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [025-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/025-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/gap_modules_r.py`, `backends/oscar_modules_r.py` and `backends/python_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/025-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/025-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U273: T20272
Paths: backends/*_finitely_presented_modules_r.py, leaves.json, audits/finitely-presented-modules-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20272 id = "T20272"
    order = 360
    prerequisites = ["T29070"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to transport maps between finite presentations and recover subquotients (`finitely-presented-modules-r.with-presentation`). Role: leaf. Items: `finitely-presented-modules-r.with-presentation` (Oscar: present_as_cokernel, presentation), `finitely-presented-modules-r.inclusion` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finitely-presented-modules-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finitely-presented-modules-r.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finitely_presented_modules_r.py` and `backends/python_finitely_presented_modules_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finitely_presented_modules_r.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finitely-presented-modules-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finitely-presented-modules-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.232: Classify finite dimensional vector spaces and split their subspaces
Deliverable: A caller can run `vector-spaces-k.basis-exists` ((1,1),(1,2) in Q^2) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Classify finite dimensional vector spaces and split their subspaces”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/vector-spaces-k.basis-exists`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U274: T20273
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20273 id = "T20273"
    order = 361
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20223", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.232. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.232. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20274 uses T20433."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20273 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U275: T20274
Paths: backends/*_vector_spaces_k.py, leaves.json, audits/vector-spaces-k.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20274 id = "T20274"
    order = 362
    prerequisites = ["T20273"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to classify finite dimensional vector spaces and split their subspaces. Role: leaf. Items: `vector-spaces-k.basis-exists` (Sage: vector space basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [vector-spaces-k](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/vector-spaces-k.md) names the domain and the method. Answer the requests of each item in `backends/sage_vector_spaces_k.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_vector_spaces_k.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/vector-spaces-k.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/vector-spaces-k.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.98: Compute kernels and homomorphisms from presentation matrices
Deliverable: A caller can run `presentations-r.presentation` (d = [6] presents ℤ/6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute kernels and homomorphisms from presentation matrices”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/presentations-r.presentation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U276: T20275
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20275 id = "T20275"
    order = 363
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20225", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.98. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.98. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20276 uses T20437."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20275 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U277: T20276
Paths: backends/*_presentations_r.py, leaves.json, audits/presentations-r.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20276 id = "T20276"
    order = 364
    prerequisites = ["T20275"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute kernels and homomorphisms from presentation matrices. Role: leaf. Items: `presentations-r.presentation` (Sage: FGP_Module), `presentations-r.to-modules` (CAP: LeftPresentations). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presentations-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presentations-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_presentations_r.py` and `backends/gap_presentations_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presentations_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presentations-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presentations-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.446: Recover Smith generators and decide isomorphism independently of the presentation
Deliverable: A caller can run `presentations-r.tietze-moves` (([2]) ∼ (diag(2,1))) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover Smith generators and decide isomorphism independently of the presentation”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/presentations-r.tietze-moves`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U411: T29071
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T29071 id = "T29071"
    order = 365
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T29035", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.446. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.446. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T29031 uses T29049."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T29071 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U371: T29031
Paths: backends/*_presentations_r.py, leaves.json, audits/presentations-r.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T29031 id = "T29031"
    order = 366
    prerequisites = ["T29071"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover Smith generators and decide isomorphism independently of the presentation. Role: leaf. Items: `presentations-r.tietze-moves` (CAP: LessGeneratorsTransformationTripleLeft). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [presentations-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/presentations-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_presentations_r.py` and `backends/gap_presentations_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_presentations_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/presentations-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/presentations-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.233: Compute Frobenius and detect nilpotents in prime characteristic
Deliverable: A caller can run `022.frobenius` (On F2[x], F(1+x)=1+x²) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute Frobenius and detect nilpotents in prime characteristic”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/022.frobenius`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U336: T28029
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28029 id = "T28029"
    order = 367
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20226", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.233. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.233. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20277 uses T20443."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28029 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U278: T20277
Paths: backends/*_commutative_rings.py, leaves.json, audits/022-commutative-rings.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20277 id = "T20277"
    order = 368
    prerequisites = ["T28029"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute Frobenius and detect nilpotents in prime characteristic. Role: leaf. Items: `022.prime-element` (Sage: is_irreducible), `022.frobenius` (Sage: frobenius_endomorphism). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [022-commutative-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/022-commutative-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_commutative_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_commutative_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/022-commutative-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/022-commutative-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.447: Factor a semilinear map by extension of scalars and test for isomorphism
Deliverable: A caller can run `071.morphism` ((Z->Z/3, Z/3 tensor Z/6=Z/3->Z/3)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Factor a semilinear map by extension of scalars and test for isomorphism”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/071.morphism`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `026.isomorphism` (Over Q x Q, the modules Q x 0 and 0 x Q are isomorphic in TotalModules through the swap, and not in Mod_R). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U279: T20278
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20278 id = "T20278"
    order = 369
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20228", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20229", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.447. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.447. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20279 uses T20449; T20280 uses T20450."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20278 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U280: T20279
Paths: backends/*_modules_over_rings_ext.py, leaves.json, audits/071-modules-over-rings-ext.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20279 id = "T20279"
    order = 370
    prerequisites = ["T20278"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a semilinear map by extension of scalars and test for isomorphism (`071.morphism`). Role: leaf. Items: `071.morphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [071-modules-over-rings-ext](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/071-modules-over-rings-ext.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_over_rings_ext.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_over_rings_ext.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/071-modules-over-rings-ext.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/071-modules-over-rings-ext.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U281: T20280
Paths: backends/*_modules_total.py, leaves.json, audits/026-modules-total.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20280 id = "T20280"
    order = 371
    prerequisites = ["T20278"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor a semilinear map by extension of scalars and test for isomorphism (`026.isomorphism`). Role: leaf. Items: `026.isomorphism` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [026-modules-total](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/026-modules-total.md) names the domain and the method. Answer the requests of each item in `backends/python_modules_total.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_modules_total.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/026-modules-total.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/026-modules-total.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.100: Recover the minimal and characteristic polynomials of an operator as a polynomial module
Deliverable: A caller can run `endomorphism-modules.from-endomorphism` ((ℤ², (x,y) ↦ (y,x))) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Recover the minimal and characteristic polynomials of an operator as a polynomial module”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/endomorphism-modules.from-endomorphism`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U282: T20281
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20281 id = "T20281"
    order = 372
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20231", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.100. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.100. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20282 uses T20454, T20455."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20281 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U283: T20282
Paths: backends/*_endomorphism_modules.py, leaves.json, audits/endomorphism-modules.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20282 id = "T20282"
    order = 373
    prerequisites = ["T20281"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to recover the minimal and characteristic polynomials of an operator as a polynomial module. Role: leaf. Items: `endomorphism-modules.from-endomorphism` (Oscar: hom), `endomorphism-modules.characteristic-presentation` (CAP: AsLeftPresentation). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [endomorphism-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/endomorphism-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_endomorphism_modules.py` and `backends/gap_endomorphism_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_endomorphism_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/endomorphism-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/endomorphism-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.101: Compute the relations and Bézout witnesses of a generated ideal
Deliverable: A caller can run `generated-ideals.syzygies` (Syz(x,y) over k[x,y] is generated by (y,−x)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute the relations and Bézout witnesses of a generated ideal”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/generated-ideals.syzygies`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U284: T20283
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20283 id = "T20283"
    order = 374
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20233", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.101. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.101. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20284 uses T20461."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20283 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U285: T20284
Paths: backends/*_generated_ideals.py, leaves.json, audits/generated-ideals.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20284 id = "T20284"
    order = 375
    prerequisites = ["T20283"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute the relations and Bézout witnesses of a generated ideal. Role: leaf. Items: `generated-ideals.free-cover-map` (Singular: ideal), `generated-ideals.syzygies` (Sage: syzygy_module), `generated-ideals.cover-ideal-comparison` (Macaulay2: image), `generated-ideals.sum-product-generators` (Singular: mult). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [generated-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/generated-ideals.md) names the domain and the method. Answer the requests of each item in `backends/singular_generated_ideals.py`, `backends/sage_generated_ideals.py` and `backends/macaulay2_generated_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_generated_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/generated-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/generated-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.102: Check a Gröbner basis and eliminate variables
Deliverable: A caller can run `groebner-ideals.buchberger-criterion` (S(x²−y,xy−1)=x−y² for {x²−y,xy−1}, which is nonzero, so this is not a basis) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Check a Gröbner basis and eliminate variables”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/groebner-ideals.buchberger-criterion`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U286: T20285
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20285 id = "T20285"
    order = 376
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20235", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.102. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.102. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20286 uses T20465."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20285 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U287: T20286
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20286 id = "T20286"
    order = 377
    prerequisites = ["T20285"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to check a Gröbner basis and eliminate variables. Role: leaf. Items: `groebner-ideals.buchberger-criterion` (Sage: basis_is_groebner). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.237: Determine which division laws yield gcds and Bézout witnesses in a domain
Deliverable: A caller can run `gcd-domains.gcd` (gcd(x²−1,x²−3x+2)=x−1 in ℚ[x]) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Determine which division laws yield gcds and Bézout witnesses in a domain”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/gcd-domains.gcd`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `bezout-domains.bezout-identity` (xgcd(12,42)=(6,−3,1)), `euclidean-domains.is-euclidean` (ℤ, K[x], ℤ[i], ℤ[ω] are Euclidean). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U337: T28030
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28030 id = "T28030"
    order = 378
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20236", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20237", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20238", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20239", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20240", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20241", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.237. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.237. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20287 uses T20466; T20288 uses T20467; T20289 uses T20468; T20290 uses T20470; T20291 uses T20471; T20292 uses T20472."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28030 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U288: T20287
Paths: backends/*_integral_domains.py, leaves.json, audits/integral-domains.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20287 id = "T20287"
    order = 379
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`integral-domains.is-integral-domain`). Role: leaf. Items: `integral-domains.is-integral-domain` (Sage: is_integral_domain), `integral-domains.associates-and-divisibility-order` (GAP: IsAssociated, StandardAssociate), `integral-domains.irreducible-element` (Sage: is_irreducible, irreducible_element). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integral-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integral-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_domains.py` and `backends/gap_integral_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integral-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integral-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U289: T20288
Paths: backends/*_gcd_domains.py, leaves.json, audits/gcd-domains.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20288 id = "T20288"
    order = 380
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`gcd-domains.gcd`). Role: leaf. Items: `gcd-domains.gcd` (Sage: gcd), `gcd-domains.content` (Sage: content, is_primitive), `gcd-domains.gcd-of-polynomials` (Sage: gcd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [gcd-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/gcd-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_gcd_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_gcd_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/gcd-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/gcd-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U290: T20289
Paths: backends/*_bezout_domains.py, leaves.json, audits/bezout-domains.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20289 id = "T20289"
    order = 381
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`bezout-domains.bezout-identity`). Role: leaf. Items: `bezout-domains.is-bezout` (own algorithm), `bezout-domains.bezout-identity` (Sage: xgcd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [bezout-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/bezout-domains.md) names the domain and the method. Answer the requests of each item in `backends/python_bezout_domains.py` and `backends/sage_bezout_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bezout_domains.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/bezout-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/bezout-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U291: T20290
Paths: backends/*_normalized_gcd_domains.py, leaves.json, audits/normalized-gcd-domains.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20290 id = "T20290"
    order = 382
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`normalized-gcd-domains.normal-form`). Role: leaf. Items: `normalized-gcd-domains.normal-form` (Sage: canonical_associate, monic). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [normalized-gcd-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/normalized-gcd-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_normalized_gcd_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_normalized_gcd_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/normalized-gcd-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/normalized-gcd-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U292: T20291
Paths: backends/*_principal_ideal_domains.py, leaves.json, audits/principal-ideal-domains.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20291 id = "T20291"
    order = 383
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`principal-ideal-domains.is-pid`). Role: leaf. Items: `principal-ideal-domains.is-pid` (PARI: bnfinit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [principal-ideal-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/principal-ideal-domains.md) names the domain and the method. Answer the requests of each item in `backends/pari_principal_ideal_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_principal_ideal_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/principal-ideal-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/principal-ideal-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U293: T20292
Paths: backends/*_euclidean_domains.py, leaves.json, audits/euclidean-domains.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20292 id = "T20292"
    order = 384
    prerequisites = ["T28030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to determine which division laws yield gcds and Bézout witnesses in a domain (`euclidean-domains.is-euclidean`). Role: leaf. Items: `euclidean-domains.is-euclidean` (Sage: is_euclidean_domain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [euclidean-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/euclidean-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_euclidean_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_euclidean_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/euclidean-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/euclidean-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.103: Factor elements and polynomials using Euclidean division and unique factorization
Deliverable: A caller can run `unique-factorization-domains.polynomial-factorisation` (x⁴+1 is irreducible over ℚ and reducible modulo every prime) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Factor elements and polynomials using Euclidean division and unique factorization”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/unique-factorization-domains.polynomial-factorisation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `euclidean-domains-with-function.function` (δ(3+4i)=25). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U294: T20293
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20293 id = "T20293"
    order = 385
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20243", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20244", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.103. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.103. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20294 uses T20475; T20295 uses T20476."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20293 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U295: T20294
Paths: backends/*_euclidean_domains_with_function.py, leaves.json, audits/euclidean-domains-with-function.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20294 id = "T20294"
    order = 386
    prerequisites = ["T20293"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor elements and polynomials using Euclidean division and unique factorization (`euclidean-domains-with-function.function`). Role: leaf. Items: `euclidean-domains-with-function.function` (Sage: euclidean_degree), `euclidean-domains-with-function.division` (Sage: quo_rem, mod). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [euclidean-domains-with-function](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/euclidean-domains-with-function.md) names the domain and the method. Answer the requests of each item in `backends/sage_euclidean_domains_with_function.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_euclidean_domains_with_function.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/euclidean-domains-with-function.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/euclidean-domains-with-function.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U296: T20295
Paths: backends/*_unique_factorization_domains.py, leaves.json, audits/unique-factorization-domains.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20295 id = "T20295"
    order = 387
    prerequisites = ["T20293"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to factor elements and polynomials using Euclidean division and unique factorization (`unique-factorization-domains.polynomial-factorisation`). Role: leaf. Items: `unique-factorization-domains.is-ufd` (Sage: is_unique_factorization_domain), `unique-factorization-domains.factorisation` (Sage: factor, factor), `unique-factorization-domains.polynomial-factorisation` (Sage: factor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [unique-factorization-domains](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/unique-factorization-domains.md) names the domain and the method. Answer the requests of each item in `backends/sage_unique_factorization_domains.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_unique_factorization_domains.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/unique-factorization-domains.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/unique-factorization-domains.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.239: Construct a splitting field and test whether an extension is Galois
Deliverable: A caller can run `023.splitting-field` (x³−2 over ℚ: degree 6) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct a splitting field and test whether an extension is Galois”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/023.splitting-field`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `023.normal-and-galois` (ℚ(ζ_n)/ℚ is Galois). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U338: T28031
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28031 id = "T28031"
    order = 388
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20245", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.239. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.239. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20296 uses T20477; T20297 uses T20477."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28031 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U297: T20296
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20296 id = "T20296"
    order = 389
    prerequisites = ["T28031"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a splitting field and test whether an extension is Galois (`023.splitting-field`). Role: leaf. Items: `023.splitting-field` (Sage: splitting_field), `023.algebraic-closure` (Sage: algebraic_closure), `023.separable-and-perfect` (Sage: is_perfect), `023.normal-and-galois` (PARI: galoisinit). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py` and `backends/pari_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U298: T20297
Paths: backends/*_fields.py, leaves.json, audits/023-fields.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20297 id = "T20297"
    order = 390
    prerequisites = ["T28031"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct a splitting field and test whether an extension is Galois (`023.inclusion-factor-field`). Role: leaf. Items: `023.inclusion-factor-field` (Sage: gcd, lcm, xgcd, quo_rem, factor, euclidean_degree). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [023-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/023-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/023-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/023-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.104: Verify prime power decompositions of integers by exact roots and factorization
Deliverable: A caller can run `integer-ring.integer-roots` (⌊√10⌋=3 remainder 1; 64=2^6 maximal; −8=(−2)³) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Verify prime power decompositions of integers by exact roots and factorization”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/integer-ring.integer-roots`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `integer-ring.prime-power-test` (81=3⁴), `integer-ring.factorisation-methods` (−360=−2³3²5; B=3 on 91·12: 12 and cofactor 91). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U299: T20298
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20298 id = "T20298"
    order = 391
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20247", "dzackgarza/lean-cas-dsl-leaf-contracts#20:T20248", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.104. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.104. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20299 uses T20480; T20300 uses T20480, T20481; T20301 uses T20481."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20298 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U300: T20299
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20299 id = "T20299"
    order = 392
    prerequisites = ["T20298"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to verify prime power decompositions of integers by exact roots and factorization (`integer-ring.to-euclidean`). Role: leaf. Items: `integer-ring.to-euclidean` (Sage: gcd), `integer-ring.is-prime` (Sage: is_prime, is_irreducible), `integer-ring.primes` (Sage: prime_range, primes_first_n, nth_prime, primes, prime_powers, prime_powers), `integer-ring.prime-search` (Sage: next_prime, previous_prime, next_prime_power, random_prime). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U301: T20300
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20300 id = "T20300"
    order = 393
    prerequisites = ["T20298"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to verify prime power decompositions of integers by exact roots and factorization (`integer-ring.integer-roots`). Role: leaf. Items: `integer-ring.integer-roots` (Sage: isqrt, is_perfect_power, perfect_power, is_power_of, nth_root, is_square), `integer-ring.prime-power-test` (Sage: is_prime_power), `integer-ring.integer-logarithm` (Sage: exact_log), `integer-ring.digits` (Sage: digits, balanced_digits, ndigits, trailing_zero_bits, popcount, nbits …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U302: T20301
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 2.25h
Agent: standard
- [ ] T20301 id = "T20301"
    order = 394
    prerequisites = ["T20298"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to verify prime power decompositions of integers by exact roots and factorization (`integer-ring.factorisation-methods`). Role: leaf. Items: `integer-ring.factorisation-methods` (Sage: factor, trial_division, smooth_part, factor_trial_division), `integer-ring.residue-sets` (Sage: quadratic_residues, coprime_integers), `integer-ring.square-guards` (Sage: isqrt, is_square). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.241: Compute polynomial gcds and recover root multiplicities over a field
Deliverable: A caller can run `polynomial-rings.roots-with-multiplicity` (x³−x²−x+1: roots 1 (2), −1 (1)) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute polynomial gcds and recover root multiplicities over a field”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/polynomial-rings.roots-with-multiplicity`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U340: T28033
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28033 id = "T28033"
    order = 395
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20252", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.241. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.241. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20306 uses T20487."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28033 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U307: T20306
Paths: backends/*_polynomial_rings.py, leaves.json, audits/polynomial-rings.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20306 id = "T20306"
    order = 396
    prerequisites = ["T28033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute polynomial gcds and recover root multiplicities over a field. Role: leaf. Items: `polynomial-rings.roots-with-multiplicity` (Sage: roots, any_root, complex_roots). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [polynomial-rings](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/polynomial-rings.md) names the domain and the method. Answer the requests of each item in `backends/sage_polynomial_rings.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_polynomial_rings.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/polynomial-rings.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/polynomial-rings.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.231: Compute a Jacobian ideal and the standard monomials of its quotient
Deliverable: A caller can run `groebner-ideals.standard-monomials` (For (x²−y,xy−1): {1,x,y}, dimension 3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Compute a Jacobian ideal and the standard monomials of its quotient”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/groebner-ideals.standard-monomials`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U335: T28028
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28028 id = "T28028"
    order = 397
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20207", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.231. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.231. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20257 uses T20395."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28028 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U258: T20257
Paths: backends/*_groebner_ideals.py, leaves.json, audits/groebner-ideals.txt, tests/**
Budget: 0.75h
Agent: standard
- [ ] T20257 id = "T20257"
    order = 398
    prerequisites = ["T28028"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to compute a Jacobian ideal and the standard monomials of its quotient. Role: leaf. Items: `groebner-ideals.standard-monomials` (Sage: normal_basis, vector_space_dimension). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [groebner-ideals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/groebner-ideals.md) names the domain and the method. Answer the requests of each item in `backends/sage_groebner_ideals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_groebner_ideals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/groebner-ideals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/groebner-ideals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.240: Construct finite fields, compare their embeddings and count points of polynomial functions
Deliverable: A caller can run `finite-fields.presentation` (x²+x+1 over F2, x²+1 over F3) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Construct finite fields, compare their embeddings and count points of polynomial functions”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/finite-fields.presentation`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `finite-fields.embeddings-and-lattice` (F_4→F_16 has 2 embeddings). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U339: T28032
Paths: contract.pin
Budget: 0.25h
Agent: weaker
- [ ] T28032 id = "T28032"
    order = 399
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20249", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.240. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.240. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20302 uses T20482; T20303 uses T20482, T20483."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T28032 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U303: T20302
Paths: backends/*_finite_fields.py, leaves.json, audits/finite-fields.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20302 id = "T20302"
    order = 400
    prerequisites = ["T28032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct finite fields, compare their embeddings and count points of polynomial functions (`finite-fields.presentation`). Role: leaf. Items: `finite-fields.existence-and-uniqueness` (Sage: FiniteFieldFactory), `finite-fields.presentation` (Sage: irreducible_element, modulus), `finite-fields.to-finite-sets` (Sage: FiniteFieldFactory, cardinality), `finite-fields.embeddings-and-lattice` (Sage: algebraic_closure, embeddings, an_embedding). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit U304: T20303
Paths: backends/*_finite_fields.py, leaves.json, audits/finite-fields.txt, tests/**
Budget: 3h
Agent: standard
- [ ] T20303 id = "T20303"
    order = 401
    prerequisites = ["T28032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to construct finite fields, compare their embeddings and count points of polynomial functions (`finite-fields.multiplicative-generator`). Role: leaf. Items: `finite-fields.multiplicative-generator` (Sage: multiplicative_generator, multiplicative_order), `finite-fields.conway-polynomials` (Sage: conway_polynomial, exists_conway_polynomial), `finite-fields.discrete-logarithm` (Sage: discrete_log), `finite-fields.squares-and-powers` (Sage: quadratic_nonresidue, is_square, nth_root). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-fields](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-fields.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_fields.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_fields.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-fields.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-fields.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v2.105: Evaluate quadratic residue symbols on integer inputs
Deliverable: A caller can run `integer-ring.legendre-symbol` ((2/7)=1 (3²=2), (3/7)=−1) in its declared region and identify unsupported inputs. The backend supplies the primitive operations for “Evaluate quadratic residue symbols on integer inputs”.
Inspect: Run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/integer-ring.legendre-symbol`. Compare the reply and the claims from `cas-peer audit leaves.json` with the expected value and its hypotheses. Check `integer-ring.kronecker-symbol` ((2/15)=1 with 2 no square mod 15; (−4/p)=1 iff p≡1 mod 4). Check the declared exclusions and negative cases.
Acceptance: just test-push

### Unit U305: T20304
Paths: contract.pin
Budget: 0.25h
Agent: standard
- [ ] T20304 id = "T20304"
    order = 402
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#20:T20251", "dzackgarza/cas-dsl#30:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v2.105. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 006 v2.105. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl. The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv before admitting backend work. Required test commits from dzackgarza/cas-dsl#30: T20305 uses T20486."
    acceptance = "The T611 check must match every sealed-inputs.tsv row for T20304 to the task list and immutable suite target. Record its receipt in task evidence. Missing or stale evidence must prevent this pin from landing. `just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit U306: T20305
Paths: backends/*_integer_ring.py, leaves.json, audits/integer-ring.txt, tests/**
Budget: 1.5h
Agent: standard
- [ ] T20305 id = "T20305"
    order = 403
    prerequisites = ["T20304"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement the operations needed to evaluate quadratic residue symbols on integer inputs. Role: leaf. Items: `integer-ring.legendre-symbol` (Sage: legendre_symbol), `integer-ring.kronecker-symbol` (Sage: kronecker_symbol, kronecker). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [integer-ring](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/integer-ring.md) names the domain and the method. Answer the requests of each item in `backends/sage_integer_ring.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integer_ring.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/integer-ring.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/integer-ring.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

<!-- itree-task-document:v1:end -->
