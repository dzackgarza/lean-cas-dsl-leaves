# Tasks for [Version 4: native implementations of forms, lattices and research computations](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/20)

The tasks below are the authority for the work of this feature. The first list was produced by `scripts/plan_versions.py` of cas-dsl from the category catalogue. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v4.3: Bilinear forms with variable value module (1 of 2)
Deliverable: programs with claims for 16 obligations of `031-bil-wform`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/031.formed`; it asks the program for the example (formed(ℤ, ℤ, xy) has b(2,3) = 6) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 1: T40001
Paths: contract.pin
Budget: 0.25h
- [ ] T40001 id = "T40001"
    order = 0
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40003"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.3. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.3. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 2: T40002
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
- [ ] T40002 id = "T40002"
    order = 1
    prerequisites = ["T40001", "dzackgarza/cas-dsl#32:T40002"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with variable value module (031-bil-wform), part 1 of 4. Role: leaf. Items: `031.formed` (own algorithm), `031.hom` (own algorithm), `031.isomorphism` (own algorithm), `031.value-only` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 3: T40003
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
- [ ] T40003 id = "T40003"
    order = 2
    prerequisites = ["T40001", "dzackgarza/cas-dsl#32:T40002", "dzackgarza/cas-dsl#32:T40003"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with variable value module (031-bil-wform), part 2 of 4. Role: leaf. Items: `031.zero-form` (own algorithm), `031.free-form` (own algorithm), `031.pairing` (Sage: FreeModuleElement.inner_product), `031.left-adjoint-map` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py` and `backends/sage_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 4: T40004
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
- [ ] T40004 id = "T40004"
    order = 3
    prerequisites = ["T40001", "dzackgarza/cas-dsl#32:T40003", "dzackgarza/cas-dsl#32:T40004"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with variable value module (031-bil-wform), part 3 of 4. Role: leaf. Items: `031.transpose` (own algorithm), `031.left-radical` (own algorithm), `031.left-defect` (own algorithm), `031.nondegenerate` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 5: T40005
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 3h
- [ ] T40005 id = "T40005"
    order = 4
    prerequisites = ["T40001", "dzackgarza/cas-dsl#32:T40004", "dzackgarza/cas-dsl#32:T40005"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with variable value module (031-bil-wform), part 4 of 4. Role: leaf. Items: `031.perfect` (own algorithm), `031.change-value` (own algorithm), `031.base-change` (own algorithm), `031.limit` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.4: Bilinear forms with variable value module (2 of 2); Bilinear forms with fixed value module (1 of 2)
Deliverable: programs with claims for 13 obligations of `031-bil-wform` and `032-bilin-module`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/031.colimit`; it asks the program for the example (The coproduct of (M,W,b), (M',W',b') has value W ⊕ W' ⊕ (M⊗M') ⊕ (M'⊗M)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 6: T40006
Paths: contract.pin
Budget: 0.25h
- [ ] T40006 id = "T40006"
    order = 5
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40007"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.4. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.4. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 7: T40007
Paths: backends/*_bil_wform.py, leaves.json, audits/031-bil-wform.txt, tests/**
Budget: 2.25h
- [ ] T40007 id = "T40007"
    order = 6
    prerequisites = ["T40006", "dzackgarza/cas-dsl#32:T40008"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with variable value module (031-bil-wform). Role: leaf. Items: `031.colimit` (own algorithm), `031.cokernel` (own algorithm), `031.tensor` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md) names the domain and the method. Answer the requests of each item in `backends/python_bil_wform.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bil_wform.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/031-bil-wform.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/031-bil-wform.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 8: T40008
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40008 id = "T40008"
    order = 7
    prerequisites = ["T40006", "dzackgarza/cas-dsl#32:T40009", "dzackgarza/cas-dsl#32:T40010"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 1 of 3. Role: leaf. Items: `032.form` (Sage: FreeQuadraticModule), `032.hom` (own algorithm), `032.restriction` (own algorithm), `032.symmetric` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 9: T40009
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40009 id = "T40009"
    order = 8
    prerequisites = ["T40006", "dzackgarza/cas-dsl#32:T40010", "dzackgarza/cas-dsl#32:T40011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 2 of 3. Role: leaf. Items: `032.alternating` (own algorithm), `032.reflexive` (own algorithm), `032.orthogonal-sum` (Sage: QuadraticForm.__add__), `032.rational-diagonal` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/sage_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 10: T40010
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 1.5h
- [ ] T40010 id = "T40010"
    order = 9
    prerequisites = ["T40006", "dzackgarza/cas-dsl#32:T40011"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 3 of 3. Role: leaf. Items: `032.orthogonal-complement` (Sage: FreeQuadraticModule_integer_symmetric.orthogonal_complement), `032.change-value` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.5: Bilinear forms with fixed value module (2 of 2)
Deliverable: programs with claims for 16 obligations of `032-bilin-module`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/032.base-change`; it asks the program for the example (⟨2⟩ over ℤ becomes ⟨2⟩ over ℚ, isometric there to ⟨8⟩) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 11: T40011
Paths: contract.pin
Budget: 0.25h
- [ ] T40011 id = "T40011"
    order = 10
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40010"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.5. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.5. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 12: T40012
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40012 id = "T40012"
    order = 11
    prerequisites = ["T40011", "dzackgarza/cas-dsl#32:T40014", "dzackgarza/cas-dsl#32:T40015"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 1 of 4. Role: leaf. Items: `032.base-change` (Sage: QuadraticForm.change_ring), `032.pulled-back` (own algorithm), `032.quotient-descent` (own algorithm), `032.connected-limits` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/sage_bilin_module.py` and `backends/python_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 13: T40013
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40013 id = "T40013"
    order = 12
    prerequisites = ["T40011", "dzackgarza/cas-dsl#32:T40015"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 2 of 4. Role: leaf. Items: `032.filtered-colimit` (own algorithm), `032.isometric` (Hecke: is_isometric_with_isometry), `032.isometry-group` (Hecke: automorphism_group_generators), `032.similitude` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/oscar_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 14: T40014
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40014 id = "T40014"
    order = 13
    prerequisites = ["T40011", "dzackgarza/cas-dsl#32:T40016"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 3 of 4. Role: leaf. Items: `032.adjoint-endomorphism` (own algorithm), `032.riesz-element` (own algorithm), `032.dual-form` (own algorithm), `032.hyperbolic` (Hecke: hyperbolic_plane_lattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/oscar_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 15: T40015
Paths: backends/*_bilin_module.py, leaves.json, audits/032-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40015 id = "T40015"
    order = 14
    prerequisites = ["T40011", "dzackgarza/cas-dsl#32:T40016", "dzackgarza/cas-dsl#32:T40017"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Bilinear forms with fixed value module (032-bilin-module), part 4 of 4. Role: leaf. Items: `032.metabolic` (own algorithm), `032.exterior-power-form` (own algorithm), `032.gram-point` (Sage: FreeQuadraticModule_generic.gram_matrix), `032.orthogonal-family` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_bilin_module.py` and `backends/sage_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/032-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/032-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.6: Arrows of fixed-value bilinear forms; Sesquilinear and hermitian forms over rings with involution (1 of 2)
Deliverable: programs with claims for 9 obligations of `033-arrows-bilin-module` and `sesquilinear-forms`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/033.arrow`; it asks the program for the example (Every f has the morphism (id_B,f): id_B → f) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 16: T40016
Paths: contract.pin
Budget: 0.25h
- [ ] T40016 id = "T40016"
    order = 15
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40013"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.6. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.6. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 17: T40017
Paths: backends/*_arrows_bilin_module.py, leaves.json, audits/033-arrows-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40017 id = "T40017"
    order = 16
    prerequisites = ["T40016", "dzackgarza/cas-dsl#32:T40020", "dzackgarza/cas-dsl#32:T40021", "dzackgarza/cas-dsl#32:T40022"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Arrows of fixed-value bilinear forms (033-arrows-bilin-module). Role: leaf. Items: `033.arrow` (own algorithm), `033.lift-mono` (own algorithm), `033.image-factorization` (own algorithm), `033.lift-transport` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_arrows_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_arrows_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/033-arrows-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/033-arrows-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 18: T40018
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 3h
- [ ] T40018 id = "T40018"
    order = 17
    prerequisites = ["T40016", "dzackgarza/cas-dsl#32:T40023"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms), part 1 of 2. Role: leaf. Items: `sesquilinear-forms.form` (Hecke: hermitian_space), `sesquilinear-forms.hermitian` (Hecke: hermitian_lattice), `sesquilinear-forms.trace-form` (Hecke: trace_lattice_with_isometry, restrict_scalars), `sesquilinear-forms.unitary-group` (Hecke: automorphism_group_generators). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/oscar_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 19: T40019
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 0.75h
- [ ] T40019 id = "T40019"
    order = 18
    prerequisites = ["T40016", "dzackgarza/cas-dsl#32:T40024"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms), part 2 of 2. Role: leaf. Items: `sesquilinear-forms.adjoint-involution` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/python_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.7: Modules with alternating forms (1 of 2)
Deliverable: programs with claims for 4 obligations of `symplectic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/symplectic-modules.symplectic-basis`; it asks the program for the example ([[0,2],[−2,0]]⊥[[0,3],[−3,0]] has type (1,6)) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 20: T40020
Paths: contract.pin
Budget: 0.25h
- [ ] T40020 id = "T40020"
    order = 19
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40015"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.7. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.7. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 21: T40021
Paths: backends/*_symplectic_modules.py, leaves.json, audits/symplectic-modules.txt, tests/**
Budget: 3h
- [ ] T40021 id = "T40021"
    order = 20
    prerequisites = ["T40020", "dzackgarza/cas-dsl#32:T40027"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with alternating forms (symplectic-modules). Role: leaf. Items: `symplectic-modules.form` (own algorithm), `symplectic-modules.symplectic-basis` (Sage: Matrix.symplectic_form), `symplectic-modules.sp-group` (Sage: Sp), `symplectic-modules.pfaffian` (Sage: Matrix.pfaffian). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_symplectic_modules.py` and `backends/sage_symplectic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_symplectic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/symplectic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/symplectic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.8: Quadratic modules with values in a module (1 of 2)
Deliverable: programs with claims for 17 obligations of `quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-modules.quadratic-map`; it asks the program for the example (q(x,y) = xy on ℤ² has b_q(e_1,e_2) = 1) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 22: T40022
Paths: contract.pin
Budget: 0.25h
- [ ] T40022 id = "T40022"
    order = 21
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40019"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.8. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.8. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 23: T40023
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40023 id = "T40023"
    order = 22
    prerequisites = ["T40022", "dzackgarza/cas-dsl#32:T40030"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules), part 1 of 5. Role: leaf. Items: `quadratic-modules.quadratic-map` (Sage: QuadraticForm), `quadratic-modules.forget` (own algorithm), `quadratic-modules.representing-module` (own algorithm), `quadratic-modules.polar` (Sage: QuadraticForm.bilinear_map). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py` and `backends/python_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 24: T40024
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40024 id = "T40024"
    order = 23
    prerequisites = ["T40022", "dzackgarza/cas-dsl#32:T40030", "dzackgarza/cas-dsl#32:T40031"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules), part 2 of 5. Role: leaf. Items: `quadratic-modules.diagonal` (own algorithm), `quadratic-modules.polar-image` (Sage: QuadraticForm.matrix), `quadratic-modules.quadratic-refinement` (own algorithm), `quadratic-modules.orthogonal-sum` (Sage: GenusSymbol_global_ring.direct_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_quadratic_modules.py` and `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 25: T40025
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40025 id = "T40025"
    order = 24
    prerequisites = ["T40022", "dzackgarza/cas-dsl#32:T40031", "dzackgarza/cas-dsl#32:T40032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules), part 3 of 5. Role: leaf. Items: `quadratic-modules.base-change` (Sage: QuadraticForm.change_ring), `quadratic-modules.change-value` (own algorithm), `quadratic-modules.tensor` (own algorithm), `quadratic-modules.radical` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py` and `backends/python_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 26: T40026
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40026 id = "T40026"
    order = 25
    prerequisites = ["T40022", "dzackgarza/cas-dsl#32:T40032"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules), part 4 of 5. Role: leaf. Items: `quadratic-modules.regular` (own algorithm), `quadratic-modules.isotropic` (own algorithm), `quadratic-modules.hyperbolic` (Sage: HyperbolicPlane_quadratic_form), `quadratic-modules.isometry-group` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_quadratic_modules.py` and `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 27: T40027
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 0.75h
- [ ] T40027 id = "T40027"
    order = 26
    prerequisites = ["T40022", "dzackgarza/cas-dsl#32:T40033"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules), part 5 of 5. Role: leaf. Items: `quadratic-modules.clifford-algebra` (Sage: CliffordAlgebra). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.9: Nondegenerate quadratic spaces over fields (1 of 2); Quadratic modules with values in a module (2 of 2)
Deliverable: programs with claims for 11 obligations of `quadratic-spaces` and `quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/quadratic-spaces.space`; it asks the program for the example ((ℚ²,diag(1,−1)) is a space) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 28: T40028
Paths: contract.pin
Budget: 0.25h
- [ ] T40028 id = "T40028"
    order = 27
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40023"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.9. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.9. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 29: T40029
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
- [ ] T40029 id = "T40029"
    order = 28
    prerequisites = ["T40028", "dzackgarza/cas-dsl#32:T40036"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 1 of 3. Role: leaf. Items: `quadratic-spaces.space` (Sage: QuadraticSpace), `quadratic-spaces.to-quadratic` (own algorithm), `quadratic-spaces.diagonalize` (Sage: QuadraticForm.rational_diagonal_form), `quadratic-spaces.squareclass` (Hecke: is_local_square, quadratic_defect). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, `backends/python_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 30: T40030
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
- [ ] T40030 id = "T40030"
    order = 29
    prerequisites = ["T40028", "dzackgarza/cas-dsl#32:T40037"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 2 of 3. Role: leaf. Items: `quadratic-spaces.hilbert-symbol` (Sage: hilbert_symbol), `quadratic-spaces.hilbert-realization` (Sage: hilbert_conductor_inverse), `quadratic-spaces.hasse-invariant` (Sage: QuadraticForm.hasse_invariant, QuadraticForm.hasse_invariant__OMeara …), `quadratic-spaces.clifford-invariant` (Sage: QuadraticForm.clifford_invariant, QuadraticForm.clifford_conductor). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 31: T40031
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 1.5h
- [ ] T40031 id = "T40031"
    order = 30
    prerequisites = ["T40028", "dzackgarza/cas-dsl#32:T40037", "dzackgarza/cas-dsl#32:T40038"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 3 of 3. Role: leaf. Items: `quadratic-spaces.signature` (Sage: QuadraticForm.signature_vector, QuadraticForm.compute_definiteness …), `quadratic-spaces.arf-invariant` (Hecke: arf_normal_form). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 32: T40032
Paths: backends/*_quadratic_modules.py, leaves.json, audits/quadratic-modules.txt, tests/**
Budget: 0.75h
- [ ] T40032 id = "T40032"
    order = 31
    prerequisites = ["T40028", "dzackgarza/cas-dsl#32:T40039"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic modules with values in a module (quadratic-modules). Role: leaf. Items: `quadratic-modules.pfister` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.10: Quadratic forms in chosen variables (1 of 2); Matrices over a ring R (6 of 6)
Deliverable: programs with claims for 12 obligations of `based-quadratic-modules` and `matrices-r`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-quadratic-modules.coefficients`; it asks the program for the example ((1,1,1) in 2 variables is x²+xy+y²) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 33: T40033
Paths: contract.pin
Budget: 0.25h
- [ ] T40033 id = "T40033"
    order = 32
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40026"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.10. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.10. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 34: T40034
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40034 id = "T40034"
    order = 33
    prerequisites = ["T40033", "dzackgarza/cas-dsl#32:T40042", "dzackgarza/cas-dsl#32:T40043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic forms in chosen variables (based-quadratic-modules), part 1 of 2. Role: leaf. Items: `based-quadratic-modules.coefficients` (Sage: QuadraticForm.coefficients, DiagonalQuadraticForm), `based-quadratic-modules.to-polynomials` (Sage: QuadraticForm.polynomial, BinaryQF.from_polynomial), `based-quadratic-modules.evaluate` (Sage: QFEvaluateVector, QFEvaluateMatrix), `based-quadratic-modules.content` (Sage: BinaryQF.content, gcd, TernaryQF.primitive, BinaryQF.is_primitive). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 35: T40035
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40035 id = "T40035"
    order = 34
    prerequisites = ["T40033", "dzackgarza/cas-dsl#32:T40043"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic forms in chosen variables (based-quadratic-modules), part 2 of 2. Role: leaf. Items: `based-quadratic-modules.discriminants` (Sage: QuadraticForm.det, QuadraticForm.disc, QuadraticForm.Gram_det), `based-quadratic-modules.adjoint` (Sage: TernaryQF.adjoint, QuadraticForm.adjoint_primitive, QuadraticForm.antiadjoint …), `based-quadratic-modules.represent-coprime` (Sage: QuadraticForm.basiclemma, QuadraticForm.basiclemmavec …), `based-quadratic-modules.ternary-xi` (Sage: TernaryQF.xi, TernaryQF.xi_rec). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 36: T40036
Paths: backends/*_matrices_r.py, leaves.json, audits/matrices-r.txt, tests/**
Budget: 3h
- [ ] T40036 id = "T40036"
    order = 35
    prerequisites = ["T40033", "dzackgarza/cas-dsl#32:T40044", "dzackgarza/cas-dsl#32:T40045"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Matrices over a ring R (matrices-r). Role: leaf. Items: `matrices-r.symmetric-diagonalization` (Sage: indefinite_factorization), `matrices-r.alternating-normal-form` (Sage: symplectic_form), `matrices-r.pfaffian` (Sage: pfaffian), `matrices-r.lll` (Sage: LLL). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md) names the domain and the method. Answer the requests of each item in `backends/sage_matrices_r.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_matrices_r.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/matrices-r.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/matrices-r.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.11: Sums of squares (1 of 2)
Deliverable: programs with claims for 2 obligations of `sums-of-squares`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/sums-of-squares.decision`; it asks the program for the example (7 is not a sum of three squares) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 37: T40037
Paths: contract.pin
Budget: 0.25h
- [ ] T40037 id = "T40037"
    order = 36
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40028"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.11. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.11. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 38: T40038
Paths: backends/*_sums_of_squares.py, leaves.json, audits/sums-of-squares.txt, tests/**
Budget: 1.5h
- [ ] T40038 id = "T40038"
    order = 37
    prerequisites = ["T40037", "dzackgarza/cas-dsl#32:T40049"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sums of squares (sums-of-squares). Role: leaf. Items: `sums-of-squares.decision` (Sage: sage.rings.sum_of_squares is_sum_of_two_squares_pyx, sage.arith.misc …), `sums-of-squares.solution` (Sage: sage.rings.sum_of_squares two_squares_pyx, three_squares_pyx, four_squares_pyx …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sums-of-squares](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sums-of-squares.md) names the domain and the method. Answer the requests of each item in `backends/sage_sums_of_squares.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sums_of_squares.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sums-of-squares.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sums-of-squares.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.31: Subobjects of fixed-value bilinear forms; Convex polyhedra over ordered fields (1 of 2)
Deliverable: programs with claims for 7 obligations of `050-subobjects-bilin-module` and `convex-polyhedra`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/050.subobject`; it asks the program for the example (⟨4⟩ → ⟨1⟩, x ↦ 2x is a subobject) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 39: T40039
Paths: contract.pin
Budget: 0.25h
- [ ] T40039 id = "T40039"
    order = 38
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40031"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.31. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.31. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 40: T40040
Paths: backends/*_subobjects_bilin_module.py, leaves.json, audits/050-subobjects-bilin-module.txt, tests/**
Budget: 3h
- [ ] T40040 id = "T40040"
    order = 39
    prerequisites = ["T40039", "dzackgarza/cas-dsl#32:T40052", "dzackgarza/cas-dsl#32:T40053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of fixed-value bilinear forms (050-subobjects-bilin-module), part 1 of 2. Role: leaf. Items: `050.subobject` (own algorithm), `050.to-module-subobjects` (Sage: FreeQuadraticModule_generic_pid.span), `050.inverse-image` (own algorithm), `050.change-lifts` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/python_subobjects_bilin_module.py` and `backends/sage_subobjects_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/050-subobjects-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/050-subobjects-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 41: T40041
Paths: backends/*_subobjects_bilin_module.py, leaves.json, audits/050-subobjects-bilin-module.txt, tests/**
Budget: 1.5h
- [ ] T40041 id = "T40041"
    order = 40
    prerequisites = ["T40039", "dzackgarza/cas-dsl#32:T40053"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Subobjects of fixed-value bilinear forms (050-subobjects-bilin-module), part 2 of 2. Role: leaf. Items: `050.saturation` (Hecke: primitive_closure), `050.isotropic` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md) names the domain and the method. Answer the requests of each item in `backends/oscar_subobjects_bilin_module.py` and `backends/python_subobjects_bilin_module.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_subobjects_bilin_module.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/050-subobjects-bilin-module.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/050-subobjects-bilin-module.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 42: T40042
Paths: backends/*_convex_polyhedra.py, leaves.json, audits/convex-polyhedra.txt, tests/**
Budget: 0.75h
- [ ] T40042 id = "T40042"
    order = 41
    prerequisites = ["T40039", "dzackgarza/cas-dsl#32:T40054"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Convex polyhedra over ordered fields (convex-polyhedra). Role: leaf. Items: `convex-polyhedra.from-inequalities` (Sage: Polyhedron). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [convex-polyhedra](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/convex-polyhedra.md) names the domain and the method. Answer the requests of each item in `backends/sage_convex_polyhedra.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_convex_polyhedra.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/convex-polyhedra.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/convex-polyhedra.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.32: Lattices in a quadratic space (1 of 2)
Deliverable: programs with claims for 16 obligations of `rational-lattices`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/rational-lattices.ambient`; it asks the program for the example (L and 2L have the same ambient) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 43: T40043
Paths: contract.pin
Budget: 0.25h
- [ ] T40043 id = "T40043"
    order = 42
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40034"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.32. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.32. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 44: T40044
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
- [ ] T40044 id = "T40044"
    order = 43
    prerequisites = ["T40043", "dzackgarza/cas-dsl#32:T40057"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices in a quadratic space (rational-lattices), part 1 of 4. Role: leaf. Items: `rational-lattices.lattice` (Sage: FreeQuadraticModule_generic_pid.span), `rational-lattices.ambient` (Hecke: ambient_space), `rational-lattices.equal` (Hecke: is_sublattice), `rational-lattices.dual` (Hecke: dual). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_rational_lattices.py` and `backends/oscar_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 45: T40045
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
- [ ] T40045 id = "T40045"
    order = 44
    prerequisites = ["T40043", "dzackgarza/cas-dsl#32:T40057", "dzackgarza/cas-dsl#32:T40058"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices in a quadratic space (rational-lattices), part 2 of 4. Role: leaf. Items: `rational-lattices.sum` (Hecke: intersect), `rational-lattices.relative-discriminant` (Hecke: discriminant_group), `rational-lattices.scale` (Hecke: scale, norm, volume), `rational-lattices.i-modular` (Hecke: is_modular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 46: T40046
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
- [ ] T40046 id = "T40046"
    order = 45
    prerequisites = ["T40043", "dzackgarza/cas-dsl#32:T40058", "dzackgarza/cas-dsl#32:T40059"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices in a quadratic space (rational-lattices), part 3 of 4. Role: leaf. Items: `rational-lattices.integral` (Hecke: is_integral), `rational-lattices.scale-space` (Hecke: rescale), `rational-lattices.index` (own algorithm), `rational-lattices.determinant-class` (Hecke: pseudo_basis). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py` and `backends/python_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 47: T40047
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 3h
- [ ] T40047 id = "T40047"
    order = 46
    prerequisites = ["T40043", "dzackgarza/cas-dsl#32:T40059"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices in a quadratic space (rational-lattices), part 4 of 4. Role: leaf. Items: `rational-lattices.localize` (Hecke: local_basis_matrix), `rational-lattices.local-modification` (Sage: local_modification), `rational-lattices.neighbours` (Sage: TernaryQF.find_p_neighbor_from_vec, QuadraticForm.neighbor_iteration …), `rational-lattices.maximal` (Hecke: maximal_integral_lattice, is_maximal_integral). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_rational_lattices.py` and `backends/sage_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.33: Torsion bilinear and quadratic modules (1 of 3)
Deliverable: programs with claims for 11 obligations of `finite-quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/finite-quadratic-modules.quadratic`; it asks the program for the example ((ℤ/2, x²/2 mod 2) has b(1,1) = ½) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 48: T40048
Paths: contract.pin
Budget: 0.25h
- [ ] T40048 id = "T40048"
    order = 47
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40037"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.33. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.33. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 49: T40049
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40049 id = "T40049"
    order = 48
    prerequisites = ["T40048", "dzackgarza/cas-dsl#32:T40062"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules), part 1 of 3. Role: leaf. Items: `finite-quadratic-modules.bilinear` (Sage: TorsionQuadraticModule), `finite-quadratic-modules.quadratic` (Sage: TorsionQuadraticForm, TorsionQuadraticModule.gram_matrix_quadratic), `finite-quadratic-modules.bilinear-of-quadratic` (own algorithm), `finite-quadratic-modules.primary` (Sage: TorsionQuadraticModule.primary_part). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 50: T40050
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40050 id = "T40050"
    order = 49
    prerequisites = ["T40048", "dzackgarza/cas-dsl#32:T40062", "dzackgarza/cas-dsl#32:T40063"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules), part 2 of 3. Role: leaf. Items: `finite-quadratic-modules.length` (Hecke: elementary_divisors), `finite-quadratic-modules.orthogonal-submodule` (Sage: TorsionQuadraticModule.orthogonal_submodule_to), `finite-quadratic-modules.isotropic-submodules` (Sage: TorsionQuadraticModule.all_submodules), `finite-quadratic-modules.orthogonal-group` (Sage: TorsionQuadraticModule.orthogonal_group). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/oscar_finite_quadratic_modules.py` and `backends/sage_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 51: T40051
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 2.25h
- [ ] T40051 id = "T40051"
    order = 50
    prerequisites = ["T40048", "dzackgarza/cas-dsl#32:T40063"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules), part 3 of 3. Role: leaf. Items: `finite-quadratic-modules.sum-and-twist` (Sage: TorsionQuadraticModule.twist), `finite-quadratic-modules.gauss-sum` (Sage: TorsionQuadraticModule.brown_invariant), `finite-quadratic-modules.weil-representation` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.34: Integral lattices over a domain (1 of 4)
Deliverable: programs with claims for 13 obligations of `034-integral-lattice`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.lattice`; it asks the program for the example ((ℤ, 2xy) is a lattice) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 52: T40052
Paths: contract.pin
Budget: 0.25h
- [ ] T40052 id = "T40052"
    order = 51
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40040"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.34. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.34. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 53: T40053
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40053 id = "T40053"
    order = 52
    prerequisites = ["T40052", "dzackgarza/cas-dsl#32:T40066", "dzackgarza/cas-dsl#32:T40067"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 1 of 4. Role: leaf. Items: `034.lattice` (Sage: IntegralLattice), `034.to-rational-lattices` (own algorithm), `034.norm` (own algorithm), `034.even` (Sage: GenusSymbol_global_ring.is_even, QuadraticForm.is_odd). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 54: T40054
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40054 id = "T40054"
    order = 53
    prerequisites = ["T40052", "dzackgarza/cas-dsl#32:T40067", "dzackgarza/cas-dsl#32:T40068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 2 of 4. Role: leaf. Items: `034.to-even-quadratic` (Sage: FreeQuadraticModule_integer_symmetric.quadratic_form), `034.even-sublattice` (Hecke: even_sublattice), `034.metric-dual` (Sage: FreeQuadraticModule_integer_symmetric.dual_lattice), `034.dual-comparison` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 55: T40055
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40055 id = "T40055"
    order = 54
    prerequisites = ["T40052", "dzackgarza/cas-dsl#32:T40068"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 3 of 4. Role: leaf. Items: `034.discriminant-group` (Sage: FreeQuadraticModule_integer_symmetric.discriminant_group), `034.discriminant-bilinear-form` (Hecke: discriminant_group), `034.discriminant-quadratic-form` (Sage: FreeQuadraticModule_integer_symmetric.discriminant_group), `034.discriminant-form-arrows` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 56: T40056
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 0.75h
- [ ] T40056 id = "T40056"
    order = 55
    prerequisites = ["T40052", "dzackgarza/cas-dsl#32:T40069"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 4 of 4. Role: leaf. Items: `034.unimodular` (Hecke: is_unimodular). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.35: Integral lattices over a domain (2 of 4)
Deliverable: programs with claims for 15 obligations of `034-integral-lattice`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.characteristic-vector`; it asks the program for the example (For ⟨1⟩^{⊥8}, w = (1,…,1), N(w) = 8 ≡ 8) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 57: T40057
Paths: contract.pin
Budget: 0.25h
- [ ] T40057 id = "T40057"
    order = 56
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40043"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.35. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.35. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 58: T40058
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40058 id = "T40058"
    order = 57
    prerequisites = ["T40057", "dzackgarza/cas-dsl#32:T40072"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 1 of 4. Role: leaf. Items: `034.characteristic-vector` (own algorithm), `034.elementary` (Hecke: is_elementary, is_primary), `034.level` (Sage: TernaryQF.level), `034.rank-one` (Sage: DiagonalQuadraticForm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/python_integral_lattice.py`, `backends/oscar_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 59: T40059
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40059 id = "T40059"
    order = 58
    prerequisites = ["T40057", "dzackgarza/cas-dsl#32:T40073"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 2 of 4. Role: leaf. Items: `034.primitive` (Hecke: is_primitive), `034.overlattice` (Sage: FreeQuadraticModule_integer_symmetric.overlattice), `034.primitive-glue` (Hecke: primitive_extension), `034.even-overlattice` (Sage: IntegralLatticeGluing). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 60: T40060
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40060 id = "T40060"
    order = 59
    prerequisites = ["T40057", "dzackgarza/cas-dsl#32:T40074"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 3 of 4. Role: leaf. Items: `034.maximal-overlattice` (Sage: FreeQuadraticModule_integer_symmetric.maximal_overlattice), `034.divisibility` (Hecke: divisibility), `034.reflection` (Hecke: reflection), `034.roots` (Hecke: root_sublattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 61: T40061
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 2.25h
- [ ] T40061 id = "T40061"
    order = 60
    prerequisites = ["T40057", "dzackgarza/cas-dsl#32:T40074", "dzackgarza/cas-dsl#32:T40075"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 4 of 4. Role: leaf. Items: `034.orthogonal-group` (Sage: FreeQuadraticModule_integer_symmetric.orthogonal_group), `034.root-lattice` (Sage: IntegralLattice), `034.even-unimodular` (Hecke: k3_lattice). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.36: Integral lattices over a domain (3 of 4); Lattices in a quadratic space (2 of 2); Nondegenerate quadratic spaces over fields (2 of 2)
Deliverable: programs with claims for 15 obligations of `034-integral-lattice`, `rational-lattices` and `quadratic-spaces`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.extend-isometry`; it asks the program for the example ((−1 on A1, 1 on E7) extends to E8) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 62: T40062
Paths: contract.pin
Budget: 0.25h
- [ ] T40062 id = "T40062"
    order = 61
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40048"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.36. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.36. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 63: T40063
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
- [ ] T40063 id = "T40063"
    order = 62
    prerequisites = ["T40062", "dzackgarza/cas-dsl#32:T40078"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice). Role: leaf. Items: `034.extend-isometry` (Hecke: primitive_extension), `034.eichler-transvection` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py` and `backends/python_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 64: T40064
Paths: backends/*_rational_lattices.py, leaves.json, audits/rational-lattices.txt, tests/**
Budget: 0.75h
- [ ] T40064 id = "T40064"
    order = 63
    prerequisites = ["T40062", "dzackgarza/cas-dsl#32:T40080"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices in a quadratic space (rational-lattices). Role: leaf. Items: `rational-lattices.real-space-lattice` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_rational_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 65: T40065
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
- [ ] T40065 id = "T40065"
    order = 64
    prerequisites = ["T40062", "dzackgarza/cas-dsl#32:T40081"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 1 of 3. Role: leaf. Items: `quadratic-spaces.reflections` (Hecke: _witts_theorem), `quadratic-spaces.witt-cancellation` (Hecke: _witts_theorem), `quadratic-spaces.local-classification` (Hecke: is_isometric), `quadratic-spaces.hasse-minkowski` (Sage: QuadraticForm.is_rationally_isometric). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/oscar_quadratic_spaces.py` and `backends/sage_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 66: T40066
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
- [ ] T40066 id = "T40066"
    order = 65
    prerequisites = ["T40062", "dzackgarza/cas-dsl#32:T40081", "dzackgarza/cas-dsl#32:T40082"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 2 of 3. Role: leaf. Items: `quadratic-spaces.isotropic` (Sage: QuadraticForm.is_isotropic, QuadraticForm.is_anisotropic …), `quadratic-spaces.witt-decomposition` (Hecke: _maximal_isotropic_subspace), `quadratic-spaces.witt-ring` (Macaulay2: makeGWClass, getAnisotropicPart), `quadratic-spaces.parametrize-quadric` (PARI: qfparam). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py`, `backends/oscar_quadratic_spaces.py`, `backends/macaulay2_quadratic_spaces.py` and `backends/pari_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 67: T40067
Paths: backends/*_quadratic_spaces.py, leaves.json, audits/quadratic-spaces.txt, tests/**
Budget: 3h
- [ ] T40067 id = "T40067"
    order = 66
    prerequisites = ["T40062", "dzackgarza/cas-dsl#32:T40082", "dzackgarza/cas-dsl#32:T40083"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Nondegenerate quadratic spaces over fields (quadratic-spaces), part 3 of 3. Role: leaf. Items: `quadratic-spaces.from-invariants` (Sage: quadratic_form_from_invariants), `quadratic-spaces.spinor-norm` (Hecke: spinor_norm), `quadratic-spaces.finite-field-count` (Sage: QuadraticForm.count_modp_solutions__by_Gauss_sum), `quadratic-spaces.quaternion` (Sage: QuaternionAlgebra). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_quadratic_spaces.py` and `backends/oscar_quadratic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_quadratic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/quadratic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/quadratic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.37: Lattices over complete discrete valuation rings and their adelic products; Torsion bilinear and quadratic modules (2 of 3)
Deliverable: programs with claims for 17 obligations of `local-lattices` and `finite-quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/local-lattices.finite-adeles`; it asks the program for the example (1/6 ∈ 𝔸_{ℚ,f}, and 1/6 ∉ ℤ̂) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 68: T40068
Paths: contract.pin
Budget: 0.25h
- [ ] T40068 id = "T40068"
    order = 67
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40052"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.37. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.37. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 69: T40069
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
- [ ] T40069 id = "T40069"
    order = 68
    prerequisites = ["T40068", "dzackgarza/cas-dsl#32:T40086"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 1 of 3. Role: leaf. Items: `local-lattices.places` (Hecke: bad_primes), `local-lattices.finite-adeles` (own algorithm), `local-lattices.ring-adeles` (own algorithm), `local-lattices.unimodular-odd` (Hecke: jordan_decomposition). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_local_lattices.py` and `backends/python_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 70: T40070
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
- [ ] T40070 id = "T40070"
    order = 69
    prerequisites = ["T40068", "dzackgarza/cas-dsl#32:T40087"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 2 of 3. Role: leaf. Items: `local-lattices.jordan` (Sage: QuadraticForm.jordan_blocks_by_scale_and_unimodular …), `local-lattices.dyadic-normal-form` (Sage: QuadraticForm.local_normal_form, QuadraticForm.local_genus_symbol), `local-lattices.isometric` (Sage: QuadraticForm.is_locally_equivalent_to), `local-lattices.represents` (Sage: QuadraticForm.is_locally_represented_number_at_place …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 71: T40071
Paths: backends/*_local_lattices.py, leaves.json, audits/local-lattices.txt, tests/**
Budget: 3h
- [ ] T40071 id = "T40071"
    order = 70
    prerequisites = ["T40068", "dzackgarza/cas-dsl#32:T40087", "dzackgarza/cas-dsl#32:T40088"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 3 of 3. Role: leaf. Items: `local-lattices.congruence-count` (Sage: QuadraticForm.count_congruence_solutions …), `local-lattices.density` (Sage: QuadraticForm.local_density, QuadraticForm.local_primitive_density …), `local-lattices.mass-factor` (Sage: QuadraticForm.conway_p_mass, QuadraticForm.conway_diagonal_factor …), `local-lattices.spinor-norm-group` (Hecke: _spinor_generators). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_local_lattices.py` and `backends/oscar_local_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_local_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/local-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/local-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 72: T40072
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 3h
- [ ] T40072 id = "T40072"
    order = 71
    prerequisites = ["T40068", "dzackgarza/cas-dsl#32:T40089"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules), part 1 of 2. Role: leaf. Items: `finite-quadratic-modules.normal-form` (Sage: TorsionQuadraticModule.normal_form), `finite-quadratic-modules.isometric` (Hecke: is_isometric_with_isometry, is_anti_isometric_with_anti_isometry), `finite-quadratic-modules.milgram` (Sage: TorsionQuadraticModule.brown_invariant), `finite-quadratic-modules.parity-delta` (Hecke: is_elementary). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py` and `backends/oscar_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 73: T40073
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 0.75h
- [ ] T40073 id = "T40073"
    order = 72
    prerequisites = ["T40068", "dzackgarza/cas-dsl#32:T40089"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules), part 2 of 2. Role: leaf. Items: `finite-quadratic-modules.witt-class` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.38: Genera and spinor genera of lattices (1 of 2); Torsion bilinear and quadratic modules (3 of 3)
Deliverable: programs with claims for 15 obligations of `lattice-genera` and `finite-quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lattice-genera.same-genus`; it asks the program for the example (E8² and D16⁺ are in one genus) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 74: T40074
Paths: contract.pin
Budget: 0.25h
- [ ] T40074 id = "T40074"
    order = 73
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40056"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.38. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.38. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 75: T40075
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
- [ ] T40075 id = "T40075"
    order = 74
    prerequisites = ["T40074", "dzackgarza/cas-dsl#32:T40092"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Genera and spinor genera of lattices (lattice-genera), part 1 of 4. Role: leaf. Items: `lattice-genera.same-genus` (Sage: Genus), `lattice-genera.symbols` (Sage: QuadraticForm.CS_genus_symbol_list, QuadraticForm.global_genus_symbol …), `lattice-genera.exists` (Sage: genera), `lattice-genera.nikulin-exists` (Sage: TorsionQuadraticModule.is_genus). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 76: T40076
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
- [ ] T40076 id = "T40076"
    order = 75
    prerequisites = ["T40074", "dzackgarza/cas-dsl#32:T40092", "dzackgarza/cas-dsl#32:T40093"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Genera and spinor genera of lattices (lattice-genera), part 2 of 4. Role: leaf. Items: `lattice-genera.nikulin-genus` (Hecke: genus), `lattice-genera.discriminant-form` (Sage: GenusSymbol_global_ring.discriminant_form), `lattice-genera.adelic-description` (own algorithm), `lattice-genera.mass` (Sage: QuadraticForm.conway_mass, QuadraticForm.conway_standard_mass …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lattice_genera.py`, `backends/sage_lattice_genera.py` and `backends/python_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 77: T40077
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
- [ ] T40077 id = "T40077"
    order = 76
    prerequisites = ["T40074", "dzackgarza/cas-dsl#32:T40093", "dzackgarza/cas-dsl#32:T40094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Genera and spinor genera of lattices (lattice-genera), part 3 of 4. Role: leaf. Items: `lattice-genera.spinor-genus` (Sage: GenusSymbol_global_ring.spinor_generators), `lattice-genera.strong-approximation` (Hecke: genus_representatives), `lattice-genera.nikulin-unique` (Hecke: spinor_genera_in_genus), `lattice-genera.sum-of-genera` (Sage: GenusSymbol_global_ring.direct_sum). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py` and `backends/oscar_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 78: T40078
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 1.5h
- [ ] T40078 id = "T40078"
    order = 77
    prerequisites = ["T40074", "dzackgarza/cas-dsl#32:T40094"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Genera and spinor genera of lattices (lattice-genera), part 4 of 4. Role: leaf. Items: `lattice-genera.representative` (Sage: GenusSymbol_global_ring.representative), `lattice-genera.embeds-in-genus` (Hecke: is_locally_represented_by). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/sage_lattice_genera.py` and `backends/oscar_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 79: T40079
Paths: backends/*_finite_quadratic_modules.py, leaves.json, audits/finite-quadratic-modules.txt, tests/**
Budget: 0.75h
- [ ] T40079 id = "T40079"
    order = 78
    prerequisites = ["T40074", "dzackgarza/cas-dsl#32:T40095"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Torsion bilinear and quadratic modules (finite-quadratic-modules). Role: leaf. Items: `finite-quadratic-modules.realize` (Sage: TorsionQuadraticModule.genus). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_finite_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_finite_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/finite-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/finite-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.39: Integral lattices with a chosen ordered basis (1 of 2)
Deliverable: programs with claims for 10 obligations of `based-lattices`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/based-lattices.gram`; it asks the program for the example ([[2,1],[1,2]] gives A2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 80: T40080
Paths: contract.pin
Budget: 0.25h
- [ ] T40080 id = "T40080"
    order = 79
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40059"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.39. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.39. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 81: T40081
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 3h
- [ ] T40081 id = "T40081"
    order = 80
    prerequisites = ["T40080", "dzackgarza/cas-dsl#32:T40098"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices with a chosen ordered basis (based-lattices), part 1 of 3. Role: leaf. Items: `based-lattices.gram` (Sage: IntegralLattice), `based-lattices.forget-basis` (own algorithm), `based-lattices.to-gram-matrix` (Hecke: gram_matrix), `based-lattices.change-basis` (Sage: QFEvaluateMatrix). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_lattices.py`, `backends/python_based_lattices.py` and `backends/oscar_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 82: T40082
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 3h
- [ ] T40082 id = "T40082"
    order = 81
    prerequisites = ["T40080", "dzackgarza/cas-dsl#32:T40099", "dzackgarza/cas-dsl#32:T40100"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices with a chosen ordered basis (based-lattices), part 2 of 3. Role: leaf. Items: `based-lattices.gram-schmidt` (Sage: QuadraticForm.rational_diagonal_form), `based-lattices.is-lll-reduced` (Hecke: is_lll_reduced), `based-lattices.lll` (Sage: FreeQuadraticModule_integer_symmetric.LLL …), `based-lattices.indefinite-lll` (PARI: qflllgram). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_lattices.py`, `backends/oscar_based_lattices.py` and `backends/pari_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 83: T40083
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 1.5h
- [ ] T40083 id = "T40083"
    order = 82
    prerequisites = ["T40080", "dzackgarza/cas-dsl#32:T40100"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices with a chosen ordered basis (based-lattices), part 3 of 3. Role: leaf. Items: `based-lattices.size-reduced` (own algorithm), `based-lattices.nearest-plane` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.40: Positive definite lattices (1 of 2)
Deliverable: programs with claims for 14 obligations of `definite-lattices`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/definite-lattices.to-euclidean`; it asks the program for the example (A2 ↦ the hexagonal lattice with minimal length √2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 84: T40084
Paths: contract.pin
Budget: 0.25h
- [ ] T40084 id = "T40084"
    order = 83
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40062"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.40. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.40. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 85: T40085
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 3h
- [ ] T40085 id = "T40085"
    order = 84
    prerequisites = ["T40084", "dzackgarza/cas-dsl#32:T40103", "dzackgarza/cas-dsl#32:T40104"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Positive definite lattices (definite-lattices), part 1 of 4. Role: leaf. Items: `definite-lattices.to-rational` (Hecke: is_positive_definite), `definite-lattices.to-euclidean` (own algorithm), `definite-lattices.short-vectors` (Sage: FreeQuadraticModule_integer_symmetric.short_vectors …), `definite-lattices.close-vectors` (Sage: FreeQuadraticModule_integer_symmetric.enumerate_close_vectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_definite_lattices.py`, `backends/python_definite_lattices.py` and `backends/sage_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 86: T40086
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 3h
- [ ] T40086 id = "T40086"
    order = 85
    prerequisites = ["T40084", "dzackgarza/cas-dsl#32:T40104"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Positive definite lattices (definite-lattices), part 2 of 4. Role: leaf. Items: `definite-lattices.voronoi-cell` (own algorithm), `definite-lattices.theta-series` (Sage: QuadraticForm.theta_series, QuadraticForm.theta_by_pari …), `definite-lattices.theta-modular` (own algorithm), `definite-lattices.theta-harmonic` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_definite_lattices.py` and `backends/sage_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 87: T40087
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 3h
- [ ] T40087 id = "T40087"
    order = 86
    prerequisites = ["T40084", "dzackgarza/cas-dsl#32:T40105"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Positive definite lattices (definite-lattices), part 3 of 4. Role: leaf. Items: `definite-lattices.theta-degree-g` (Sage: QuadraticForm.theta_series_degree_2), `definite-lattices.automorphism-group` (Sage: QuadraticForm.automorphism_group, TernaryQF.automorphisms …), `definite-lattices.isometry` (Sage: QuadraticForm.is_globally_equivalent_to), `definite-lattices.perfect-form` (PARI: qfperfection). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/sage_definite_lattices.py` and `backends/pari_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 88: T40088
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 1.5h
- [ ] T40088 id = "T40088"
    order = 87
    prerequisites = ["T40084", "dzackgarza/cas-dsl#32:T40105", "dzackgarza/cas-dsl#32:T40106"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Positive definite lattices (definite-lattices), part 4 of 4. Role: leaf. Items: `definite-lattices.sublattices` (own algorithm), `definite-lattices.niemeier` (Hecke: genus_representatives). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_definite_lattices.py` and `backends/oscar_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.41: Integral lattices over a domain (4 of 4); Integral lattices with a chosen ordered basis (2 of 2); Genera and spinor genera of lattices (2 of 2); and 2 more categories
Deliverable: programs with claims for 16 obligations of `034-integral-lattice`, `based-lattices`, `lattice-genera`, `definite-lattices` and `based-quadratic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/034.orthogonal-decomposition`; it asks the program for the example (A1⊥A1⊥A2 has 3 components) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 89: T40089
Paths: contract.pin
Budget: 0.25h
- [ ] T40089 id = "T40089"
    order = 88
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40068"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.41. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.41. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 90: T40090
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 3h
- [ ] T40090 id = "T40090"
    order = 89
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40109"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 1 of 2. Role: leaf. Items: `034.orthogonal-decomposition` (Hecke: irreducible_components), `034.primitive-embedding-exists` (Hecke: embed_in_unimodular), `034.o-plus` (own algorithm), `034.isometric` (Sage: QuadraticForm.is_globally_equivalent_to). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/oscar_integral_lattice.py`, `backends/python_integral_lattice.py` and `backends/sage_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 91: T40091
Paths: backends/*_integral_lattice.py, leaves.json, audits/034-integral-lattice.txt, tests/**
Budget: 1.5h
- [ ] T40091 id = "T40091"
    order = 90
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40109", "dzackgarza/cas-dsl#32:T40110"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices over a domain (034-integral-lattice), part 2 of 2. Role: leaf. Items: `034.represents` (Sage: QuadraticForm.is_locally_represented_number), `034.homogeneous-space` (Hecke: vectors_of_square_and_divisibility). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md) names the domain and the method. Answer the requests of each item in `backends/sage_integral_lattice.py` and `backends/oscar_integral_lattice.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_integral_lattice.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/034-integral-lattice.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/034-integral-lattice.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 92: T40092
Paths: backends/*_based_lattices.py, leaves.json, audits/based-lattices.txt, tests/**
Budget: 2.25h
- [ ] T40092 id = "T40092"
    order = 91
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40111"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral lattices with a chosen ordered basis (based-lattices). Role: leaf. Items: `based-lattices.hkz` (own algorithm), `based-lattices.minkowski` (Sage: QuadraticForm.minkowski_reduction …), `based-lattices.short-basis` (Sage: QuadraticForm.basis_of_short_vectors). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_based_lattices.py` and `backends/sage_based_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 93: T40093
Paths: backends/*_lattice_genera.py, leaves.json, audits/lattice-genera.txt, tests/**
Budget: 3h
- [ ] T40093 id = "T40093"
    order = 92
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40112"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Genera and spinor genera of lattices (lattice-genera). Role: leaf. Items: `lattice-genera.finite-classes` (Hecke: genus_representatives), `lattice-genera.representatives` (Sage: GenusSymbol_global_ring.representatives, GenusSymbol_global_ring.representative), `lattice-genera.neighbour-graph` (own algorithm), `lattice-genera.siegel-weil` (Sage: QuadraticForm.siegel_product). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lattice_genera.py`, `backends/sage_lattice_genera.py` and `backends/python_lattice_genera.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lattice_genera.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lattice-genera.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lattice-genera.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 94: T40094
Paths: backends/*_definite_lattices.py, leaves.json, audits/definite-lattices.txt, tests/**
Budget: 0.75h
- [ ] T40094 id = "T40094"
    order = 93
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40113"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Positive definite lattices (definite-lattices). Role: leaf. Items: `definite-lattices.ade-classification` (Hecke: root_lattice_recognition). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_definite_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_definite_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/definite-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/definite-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 95: T40095
Paths: backends/*_based_quadratic_modules.py, leaves.json, audits/based-quadratic-modules.txt, tests/**
Budget: 1.5h
- [ ] T40095 id = "T40095"
    order = 94
    prerequisites = ["T40089", "dzackgarza/cas-dsl#32:T40114"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Quadratic forms in chosen variables (based-quadratic-modules). Role: leaf. Items: `based-quadratic-modules.equivalent` (Sage: QuadraticForm.is_globally_equivalent_to, QuadraticForm.is_rationally_isometric), `based-quadratic-modules.reduce-ternary` (Sage: QuadraticForm.reduced_ternary_form__Dickson). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md) names the domain and the method. Answer the requests of each item in `backends/sage_based_quadratic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_based_quadratic_modules.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/based-quadratic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/based-quadratic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.42: Integral binary quadratic forms; Continued fractions (2 of 2); Real and complex numbers given by approximation procedures (2 of 2)
Deliverable: programs with claims for 13 obligations of `binary-quadratic-forms`, `continued-fractions` and `effective-reals`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/binary-quadratic-forms.fundamental-discriminant`; it asks the program for the example (−4, 5, 8, −23 are fundamental) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 96: T40096
Paths: contract.pin
Budget: 0.25h
- [ ] T40096 id = "T40096"
    order = 95
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40073"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.42. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.42. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 97: T40097
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 3h
- [ ] T40097 id = "T40097"
    order = 96
    prerequisites = ["T40096", "dzackgarza/cas-dsl#32:T40117"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral binary quadratic forms (binary-quadratic-forms), part 1 of 3. Role: leaf. Items: `binary-quadratic-forms.form` (Sage: BinaryQF, BinaryQF.principal, BinaryQF.discriminant), `binary-quadratic-forms.to-quadratic` (Sage: BinaryQF.polynomial), `binary-quadratic-forms.fundamental-discriminant` (PARI: isfundamental, coredisc, quaddisc), `binary-quadratic-forms.reduced` (Sage: BinaryQF.is_reduced, BinaryQF_reduced_representatives). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py` and `backends/pari_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 98: T40098
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 3h
- [ ] T40098 id = "T40098"
    order = 97
    prerequisites = ["T40096", "dzackgarza/cas-dsl#32:T40117", "dzackgarza/cas-dsl#32:T40118"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral binary quadratic forms (binary-quadratic-forms), part 2 of 3. Role: leaf. Items: `binary-quadratic-forms.reduce` (Sage: BinaryQF.reduced_form, BinaryQF.cycle), `binary-quadratic-forms.automorphs` (PARI: quadunitnorm), `binary-quadratic-forms.to-ideals` (Sage: BinaryQF.form_class), `binary-quadratic-forms.composition` (PARI: qfbcomp, qfbpow, nucomp, nupow). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py` and `backends/pari_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 99: T40099
Paths: backends/*_binary_quadratic_forms.py, leaves.json, audits/binary-quadratic-forms.txt, tests/**
Budget: 2.25h
- [ ] T40099 id = "T40099"
    order = 98
    prerequisites = ["T40096", "dzackgarza/cas-dsl#32:T40118", "dzackgarza/cas-dsl#32:T40119"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Integral binary quadratic forms (binary-quadratic-forms), part 3 of 3. Role: leaf. Items: `binary-quadratic-forms.genera` (Sage: TernaryQF.xi), `binary-quadratic-forms.solve` (Sage: BinaryQF.solve_integer), `binary-quadratic-forms.cm-point` (Sage: BinaryQF.complex_point). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md) names the domain and the method. Answer the requests of each item in `backends/sage_binary_quadratic_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_binary_quadratic_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/binary-quadratic-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/binary-quadratic-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 100: T40100
Paths: backends/*_continued_fractions.py, leaves.json, audits/continued-fractions.txt, tests/**
Budget: 0.75h
- [ ] T40100 id = "T40100"
    order = 99
    prerequisites = ["T40096", "dzackgarza/cas-dsl#32:T40120"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Continued fractions (continued-fractions). Role: leaf. Items: `continued-fractions.pell` (Sage: sage.rings.continued_fraction ContinuedFraction_periodic.period_length). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [continued-fractions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/continued-fractions.md) names the domain and the method. Answer the requests of each item in `backends/sage_continued_fractions.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_continued_fractions.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/continued-fractions.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/continued-fractions.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 101: T40101
Paths: backends/*_effective_reals.py, leaves.json, audits/effective-reals.txt, tests/**
Budget: 0.75h
- [ ] T40101 id = "T40101"
    order = 100
    prerequisites = ["T40096", "dzackgarza/cas-dsl#32:T40121"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Real and complex numbers given by approximation procedures (effective-reals). Role: leaf. Items: `effective-reals.integer-relation` (Sage: sage.rings.real_mpfr RealNumber.algebraic_dependency, sage.rings.complex_mpfr …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [effective-reals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/effective-reals.md) names the domain and the method. Answer the requests of each item in `backends/sage_effective_reals.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_effective_reals.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/effective-reals.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/effective-reals.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.43: Lattices with a group action
Deliverable: programs with claims for 8 obligations of `equivariant-lattices`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/equivariant-lattices.action`; it asks the program for the example ((U, swap) with G = C_2) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 102: T40102
Paths: contract.pin
Budget: 0.25h
- [ ] T40102 id = "T40102"
    order = 101
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40075"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.43. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.43. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 103: T40103
Paths: backends/*_equivariant_lattices.py, leaves.json, audits/equivariant-lattices.txt, tests/**
Budget: 3h
- [ ] T40103 id = "T40103"
    order = 102
    prerequisites = ["T40102", "dzackgarza/cas-dsl#32:T40124", "dzackgarza/cas-dsl#32:T40125"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices with a group action (equivariant-lattices), part 1 of 2. Role: leaf. Items: `equivariant-lattices.action` (Oscar: integer_lattice_with_isometry), `equivariant-lattices.invariant` (Oscar: invariant_lattice, coinvariant_lattice, invariant_coinvariant_pair), `equivariant-lattices.centralizer` (Oscar: image_centralizer_in_Oq), `equivariant-lattices.involutions` (Oscar: enumerate_classes_of_lattices_with_isometry). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_equivariant_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_equivariant_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/equivariant-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/equivariant-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 104: T40104
Paths: backends/*_equivariant_lattices.py, leaves.json, audits/equivariant-lattices.txt, tests/**
Budget: 3h
- [ ] T40104 id = "T40104"
    order = 103
    prerequisites = ["T40102", "dzackgarza/cas-dsl#32:T40125"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices with a group action (equivariant-lattices), part 2 of 2. Role: leaf. Items: `equivariant-lattices.isotypic` (own algorithm), `equivariant-lattices.invariant-forms` (own algorithm), `equivariant-lattices.hermitian-transfer` (Oscar: hermitian_structure), `equivariant-lattices.classify-finite-order` (Oscar: enumerate_classes_of_lattices_with_isometry, representatives_of_hermitian_type …). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_equivariant_lattices.py` and `backends/oscar_equivariant_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_equivariant_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/equivariant-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/equivariant-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.44: Hyperbolic spaces (1 of 2); Rational polyhedral cones in lattices (2 of 3)
Deliverable: programs with claims for 16 obligations of `hyperbolic-spaces` and `rational-cones`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/hyperbolic-spaces.hyperboloid`; it asks the program for the example (n = 1: x = (sinh s,cosh s), d = |s−s'|) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 105: T40105
Paths: contract.pin
Budget: 0.25h
- [ ] T40105 id = "T40105"
    order = 104
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40079"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.44. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.44. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 106: T40106
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
- [ ] T40106 id = "T40106"
    order = 105
    prerequisites = ["T40105", "dzackgarza/cas-dsl#32:T40128"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Hyperbolic spaces (hyperbolic-spaces), part 1 of 4. Role: leaf. Items: `hyperbolic-spaces.hyperboloid` (Sage: HyperbolicModelHM), `hyperbolic-spaces.models` (Sage: HyperbolicModelUHP, HyperbolicModelPD, HyperbolicModelKM, HyperbolicModelHM), `hyperbolic-spaces.distance` (Sage: HyperbolicModel.dist), `hyperbolic-spaces.boundary` (Sage: HyperbolicPoint.is_boundary). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 107: T40107
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
- [ ] T40107 id = "T40107"
    order = 106
    prerequisites = ["T40105", "dzackgarza/cas-dsl#32:T40128", "dzackgarza/cas-dsl#32:T40129"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Hyperbolic spaces (hyperbolic-spaces), part 2 of 4. Role: leaf. Items: `hyperbolic-spaces.geodesic` (Sage: HyperbolicGeodesic, HyperbolicGeodesic.ideal_endpoints …), `hyperbolic-spaces.geodesic-pairs` (Sage: HyperbolicGeodesic.intersection, HyperbolicGeodesic.is_asymptotically_parallel …), `hyperbolic-spaces.isometry-group` (Sage: HyperbolicIsometry, HyperbolicIsometry.matrix …), `hyperbolic-spaces.classification` (Sage: HyperbolicIsometry.classification). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 108: T40108
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 3h
- [ ] T40108 id = "T40108"
    order = 107
    prerequisites = ["T40105", "dzackgarza/cas-dsl#32:T40129"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Hyperbolic spaces (hyperbolic-spaces), part 3 of 4. Role: leaf. Items: `hyperbolic-spaces.translation-length` (Sage: HyperbolicIsometry.translation_length, HyperbolicIsometry.axis …), `hyperbolic-spaces.isometry-from-data` (Sage: HyperbolicModel.isometry_from_fixed_points), `hyperbolic-spaces.reflection` (Sage: HyperbolicGeodesic.reflection_involution), `hyperbolic-spaces.horospheres` (SnapPy: cusp_neighborhood). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/sage_hyperbolic_spaces.py` and `backends/snappy_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 109: T40109
Paths: backends/*_hyperbolic_spaces.py, leaves.json, audits/hyperbolic-spaces.txt, tests/**
Budget: 1.5h
- [ ] T40109 id = "T40109"
    order = 108
    prerequisites = ["T40105", "dzackgarza/cas-dsl#32:T40130"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Hyperbolic spaces (hyperbolic-spaces), part 4 of 4. Role: leaf. Items: `hyperbolic-spaces.polyhedra` (Oscar: vinberg_algorithm), `hyperbolic-spaces.discrete-group` (SnapPy: dirichlet_domain, DirichletDomain). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md) names the domain and the method. Answer the requests of each item in `backends/oscar_hyperbolic_spaces.py` and `backends/snappy_hyperbolic_spaces.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_hyperbolic_spaces.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/hyperbolic-spaces.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/hyperbolic-spaces.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 110: T40110
Paths: backends/*_rational_cones.py, leaves.json, audits/rational-cones.txt, tests/**
Budget: 1.5h
- [ ] T40110 id = "T40110"
    order = 109
    prerequisites = ["T40105", "dzackgarza/cas-dsl#32:T40131"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Rational polyhedral cones in lattices (rational-cones). Role: leaf. Items: `rational-cones.face-lattice` (Sage: ConvexRationalPolyhedralCone.face_lattice, ConvexRationalPolyhedralCone.facets …), `rational-cones.extreme-rays` (Sage: IntegralRayCollection.rays, ConvexRationalPolyhedralCone.lines). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [rational-cones](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-cones.md) names the domain and the method. Answer the requests of each item in `backends/sage_rational_cones.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_rational_cones.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/rational-cones.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/rational-cones.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.45: Lattices of signature and reflective geometry (1 of 2); Sesquilinear and hermitian forms over rings with involution (2 of 2)
Deliverable: programs with claims for 15 obligations of `lorentzian-lattices` and `sesquilinear-forms`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/lorentzian-lattices.light-cone`; it asks the program for the example (In U: x y > 0 has components x,y>0 and x,y<0) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 111: T40111
Paths: contract.pin
Budget: 0.25h
- [ ] T40111 id = "T40111"
    order = 110
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40083"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.45. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.45. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 112: T40112
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
- [ ] T40112 id = "T40112"
    order = 111
    prerequisites = ["T40111", "dzackgarza/cas-dsl#32:T40134"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices of signature and reflective geometry (lorentzian-lattices), part 1 of 4. Role: leaf. Items: `lorentzian-lattices.light-cone` (own algorithm), `lorentzian-lattices.hyperbolic-space` (own algorithm), `lorentzian-lattices.walls` (Oscar: separating_hyperplanes), `lorentzian-lattices.weyl-group` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/python_lorentzian_lattices.py` and `backends/oscar_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 113: T40113
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
- [ ] T40113 id = "T40113"
    order = 112
    prerequisites = ["T40111", "dzackgarza/cas-dsl#32:T40135"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices of signature and reflective geometry (lorentzian-lattices), part 2 of 4. Role: leaf. Items: `lorentzian-lattices.chamber` (Oscar: vinberg_algorithm), `lorentzian-lattices.coxeter-diagram` (Oscar: vinberg_algorithm), `lorentzian-lattices.finite-volume` (own algorithm), `lorentzian-lattices.vinberg` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py` and `backends/python_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 114: T40114
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 3h
- [ ] T40114 id = "T40114"
    order = 113
    prerequisites = ["T40111", "dzackgarza/cas-dsl#32:T40135", "dzackgarza/cas-dsl#32:T40136"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices of signature and reflective geometry (lorentzian-lattices), part 3 of 4. Role: leaf. Items: `lorentzian-lattices.reflective` (Oscar: vinberg_algorithm), `lorentzian-lattices.cusps` (Hecke: genus_representatives), `lorentzian-lattices.weyl-vector` (Oscar: borcherds_method), `lorentzian-lattices.folding` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py` and `backends/python_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 115: T40115
Paths: backends/*_lorentzian_lattices.py, leaves.json, audits/lorentzian-lattices.txt, tests/**
Budget: 0.75h
- [ ] T40115 id = "T40115"
    order = 114
    prerequisites = ["T40111", "dzackgarza/cas-dsl#32:T40136"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Lattices of signature and reflective geometry (lorentzian-lattices), part 4 of 4. Role: leaf. Items: `lorentzian-lattices.gram-example` (Oscar: vinberg_algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md) names the domain and the method. Answer the requests of each item in `backends/oscar_lorentzian_lattices.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_lorentzian_lattices.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/lorentzian-lattices.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/lorentzian-lattices.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

### Unit 116: T40116
Paths: backends/*_sesquilinear_forms.py, leaves.json, audits/sesquilinear-forms.txt, tests/**
Budget: 1.5h
- [ ] T40116 id = "T40116"
    order = 115
    prerequisites = ["T40111", "dzackgarza/cas-dsl#32:T40137"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms). Role: leaf. Items: `sesquilinear-forms.hermitian-lattice` (Hecke: hermitian_lattice, jordan_decomposition), `sesquilinear-forms.hermitian-genus` (Hecke: genus, genus_representatives, mass, hermitian_genera). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md) names the domain and the method. Answer the requests of each item in `backends/oscar_sesquilinear_forms.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_sesquilinear_forms.py`. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/sesquilinear-forms.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/sesquilinear-forms.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

## Milestone v4.46: Modules with alternating forms (2 of 2)
Deliverable: programs with claims for 1 obligation of `symplectic-modules`, and the audit that shows which regions are covered and which are open
Inspect: run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/symplectic-modules.lagrangian`; it asks the program for the example (In ℤ², every primitive line is Lagrangian) and prints `ok` for each scenario of a claimed region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open
Acceptance: just test-push

### Unit 117: T40117
Paths: contract.pin
Budget: 0.25h
- [ ] T40117 id = "T40117"
    order = 116
    prerequisites = ["dzackgarza/lean-cas-dsl-leaf-contracts#22:T40085"]
    requirements = ["FR-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the contract revision to milestone v4.46. Role: integration. Set `contract.pin` to the revision published by lean-cas-dsl-leaf-contracts 008 v4.46. Earlier claims stay admitted and the new obligations are listed as open. Change nothing else; no other task of the milestone changes a revision. Working rules: [docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl."
    acceptance = "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0."

### Unit 118: T40118
Paths: backends/*_symplectic_modules.py, leaves.json, audits/symplectic-modules.txt, tests/**
Budget: 0.75h
- [ ] T40118 id = "T40118"
    order = 117
    prerequisites = ["T40117", "dzackgarza/cas-dsl#32:T40140"]
    requirements = ["FR-001", "FR-002", "FR-003", "FR-004"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Implement Modules with alternating forms (symplectic-modules). Role: leaf. Items: `symplectic-modules.lagrangian` (own algorithm). Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md) names the domain and the method. Answer the requests of each item in `backends/python_symplectic_modules.py`, with the engine function that stands after the item in the list above. If this function does not give the value on the whole region of the `compute:` line, serve the part that it covers, or use another system of the `engines:` line in `backends/<system>_symplectic_modules.py`. Own algorithm means: implement the method of the `compute:` line, because no installed system has it. Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another published class. Put a region that is started and not finished under `inProgress` and leave every other region undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of routes of a category without an answer, give the answer in `answers` as `docs/claims.md` of the contract describes. Write the blocks of these items from the audit to `audits/symplectic-modules.txt`. Tests of the programs themselves stand in `tests/`. Working rules: [docs/roles/leaf.md](../../docs/roles/leaf.md)."
    acceptance = "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed `audits/symplectic-modules.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0."

<!-- itree-task-document:v1:end -->
